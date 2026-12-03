"""Fetching a web page so it can be kept, or read to a model.

Two things this deliberately does not do.

**It does not try to be clever about extraction.** No readability heuristics, no
main-column detection: script and style go, tags are dropped, whitespace is
collapsed. A clever extractor that silently discards the part somebody wanted is
worse than a plain one that keeps everything, and it would be a dependency.

**It does not trust the URL.** This runs on a server that can very likely reach
a router's admin page, a metadata endpoint, and every other service on the same
machine -- LLeMbas itself included. A fetcher that takes a URL from a user, or
worse from a model, is a request-forgery hole unless something stops it, so
addresses are checked after resolution and redirects are followed by hand.
"""

from __future__ import annotations

import asyncio
import ipaddress
import logging
import re
import socket
from dataclasses import dataclass
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse, urlunparse

import httpcore
import httpx
import nh3

from lembas import __version__
from lembas.services import transport

log = logging.getLogger(__name__)

# Pages are kept as text, so the ceiling is about what is worth reading rather
# than what will fit on disk.
MAX_PAGE_BYTES = 5 * 1024 * 1024
MAX_TEXT_CHARS = 120_000
MAX_REDIRECTS = 5
TIMEOUT = 20.0
# The whole of one fetch, redirects and a slow trickle of a body included:
# `TIMEOUT` is per read, so a server sending a byte a second never meets it.
DEADLINE = 45.0

# Sent because a plain httpx user agent is blocked by a good number of sites,
# and being honest about what this is beats impersonating a browser.
# The identity is the family's one form, `llembas-<product>/<version>`, inside
# the "compatible" shape those sites let through.
USER_AGENT = f"Mozilla/5.0 (compatible; llembas-server/{__version__}; +https://llembas.eu)"

# <head> goes wholesale, which takes script, style and the title with it. The
# title is pulled out of the raw HTML first, so removing it here is what stops
# it appearing again as the opening line of the body.
#
# Both are found by searching, never by a lazy `<tag>.*?</tag>`: on a page of
# opening tags that are never closed such a pattern tries every opening against
# the whole rest of the page, and 100 KB of `<title>` held the event loop for
# twenty seconds -- from a page anybody, or a model, may ask to have fetched.
_DROPPED_OPEN = re.compile(r"<(head|script|style|noscript|template|svg)\b", re.IGNORECASE)
_ASCII_LOWER = str.maketrans("ABCDEFGHIJKLMNOPQRSTUVWXYZ", "abcdefghijklmnopqrstuvwxyz")


def _lower(html: str) -> str:
    """Lower case with every character where it was: `str.lower` can change a
    string's length, and what is found in this is cut out of the original."""
    lower = html.lower()
    return lower if len(lower) == len(html) else html.translate(_ASCII_LOWER)


def page_title(html: str) -> str:
    """What is inside the first `<title>…</title>`, as written; "" without one."""
    lower = _lower(html)
    start = lower.find("<title")
    while start >= 0 and lower[start + 6 : start + 7] not in (">", " ", "\n", "\t", "\r", "/"):
        start = lower.find("<title", start + 1)
    if start < 0:
        return ""
    opened = lower.find(">", start)
    closed = lower.find("</title", opened) if opened >= 0 else -1
    return html[opened + 1 : closed] if closed >= 0 else ""


def _without_dropped(html: str) -> str:
    """The page with every `<script>…</script>` and its kind replaced by a space."""
    lower = _lower(html)
    kept: list[str] = []
    at = 0
    unclosed: set[str] = set()
    for found in _DROPPED_OPEN.finditer(lower):
        tag = found.group(1)
        if found.start() < at or tag in unclosed:
            continue
        opened = lower.find(">", found.end())
        if opened < 0:
            break
        closed = lower.find(f"</{tag}>", opened + 1)
        if closed < 0:
            # None after this one closes either: do not look again.
            unclosed.add(tag)
            continue
        kept.append(html[at : found.start()])
        kept.append(" ")
        at = closed + len(tag) + 3
    kept.append(html[at:])
    return "".join(kept)


# Content types that are text but are not spelled `text/*`. The sniff below was
# written for "save this page into my library" and refused every one of them,
# which meant every JSON API there is -- wrong for the link-attach path already,
# and unusable once a model can ask for a URL itself. Widened by exactly this
# list plus the `+json` / `+xml` suffixes, and no further: images, PDFs and
# application/octet-stream still raise, because handing a model five megabytes
# of binary is the thing the refusal was for.
_TEXTUAL = frozenset(
    {
        "application/json",
        "application/xml",
        "application/xhtml+xml",
        "application/javascript",
        "application/x-ndjson",
        "application/yaml",
        "application/x-yaml",
        "application/toml",
        "application/sql",
    }
)
# Tags that end a line of prose. Turning them into newlines before the tags are
# stripped is the difference between readable text and one enormous paragraph.
_BREAKS = re.compile(
    r"</(p|div|section|article|li|tr|h[1-6]|blockquote|pre)\s*>|<br\s*/?>",
    re.IGNORECASE,
)


class FetchError(Exception):
    """A refused or failed fetch, with a message fit to show a user."""

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


@dataclass
class Fetched:
    url: str
    title: str
    text: str
    truncated: bool = False


def _is_public(address: str) -> bool:
    """Whether an IP is one this server should be willing to fetch from.

    Loopback reaches LLeMbas and every other local service. Private ranges reach
    the rest of the network the server sits on. Link-local covers cloud metadata
    endpoints, which is where credentials live.
    """
    try:
        ip = ipaddress.ip_address(address)
    except ValueError:
        return False
    # An IPv4 address written as IPv6 is judged as the address it reaches.
    ip = getattr(ip, "ipv4_mapped", None) or ip
    # `is_global` beside the list of what is not: the shared range carriers
    # and overlay networks hand out (100.64.0.0/10), where a cloud's metadata
    # service can also live, is neither private nor reserved, and is not public.
    return ip.is_global and not (
        ip.is_private
        or ip.is_loopback
        or ip.is_link_local
        or ip.is_multicast
        or ip.is_reserved
        or ip.is_unspecified
        or getattr(ip, "is_site_local", False)
    )


def check_address(url: str, *, allow_private: bool = False) -> str:
    """What can be judged of a URL without looking its name up: http or https,
    a host, and -- when the host is an address -- a public one. Returns it
    normalised; raises FetchError if refused.

    The name itself is vetted where the connection is made
    (`guarded_client`), once, on the addresses actually connected to."""
    try:
        parsed = urlparse(url.strip())
    except ValueError as exc:
        raise FetchError("That does not look like a URL.") from exc

    if parsed.scheme not in ("http", "https"):
        raise FetchError("Only http and https addresses can be fetched.")
    if not parsed.hostname:
        raise FetchError("That URL has no host.")
    if not allow_private:
        try:
            literal = ipaddress.ip_address(parsed.hostname)
        except ValueError:
            literal = None
        if literal is not None and not _is_public(str(literal)):
            raise _refused(parsed.hostname)
    return urlunparse(parsed)


def _refused(host: str) -> FetchError:
    return FetchError(
        f"{host} resolves to a private or local address. "
        "An administrator can allow this under Admin → Web search if "
        "fetching from this network is intended."
    )


def check_url(url: str, *, allow_private: bool = False) -> str:
    """Validate a URL and return it normalised. Raises FetchError if refused.

    Looks the name up, on the calling thread: for a form's early answer. A
    request is made through `guarded_client`, which vets the addresses it
    connects to whatever this said earlier."""
    checked = check_address(url, allow_private=allow_private)
    if not allow_private:
        host = urlparse(checked).hostname or ""
        try:
            # Resolved, not parsed: a hostname pointing at 127.0.0.1 is the
            # obvious way past a check that only looks at the text of the URL.
            resolved = socket.getaddrinfo(host, None)
        except socket.gaierror as exc:
            raise FetchError(f"Could not resolve {host}.") from exc

        addresses = {info[4][0] for info in resolved}
        # Every address, not any: a name resolving to one public and one private
        # address must not be usable to reach the private one.
        if not addresses or not all(_is_public(address) for address in addresses):
            raise _refused(host)
    return checked


# --- Connecting only where the check said --------------------------------------------
# A name checked and then connected to is looked up twice, and its owner can
# answer differently the second time (DNS rebinding): public for the check,
# the router a moment later. So the guarded client does not check and then
# connect; it looks the name up once, off the event loop, vets every address,
# and connects to a vetted address itself -- the URL's name still goes in
# `Host` and in the TLS handshake (SNI), because httpx sends those from the URL,
# not from the address connected to. Every new connection is vetted the same
# way, so every redirect is too.


async def resolve(host: str, port: int) -> list[str]:
    """The addresses of `host`, in the resolver's order. Off the event loop
    (`loop.getaddrinfo` runs in the default executor). Replaced in tests."""
    loop = asyncio.get_running_loop()
    try:
        infos = await loop.getaddrinfo(host, port, type=socket.SOCK_STREAM)
    except socket.gaierror as exc:
        raise FetchError(f"Could not resolve {host}.") from exc
    out: list[str] = []
    for info in infos:
        address = str(info[4][0])
        if address not in out:
            out.append(address)
    return out


class _VettedBackend(httpcore.AsyncNetworkBackend):
    """httpcore's network backend, connecting only to vetted addresses.

    A refusal is a `FetchError`, which httpx passes through unchanged (it
    maps only httpcore's own errors), so a caller sees the guard's sentence."""

    def __init__(self, allow_private: bool, inner: httpcore.AsyncNetworkBackend | None = None):
        from httpcore._backends.auto import AutoBackend

        self.allow_private = allow_private
        self.inner = inner or AutoBackend()

    async def connect_tcp(self, host, port, timeout=None, local_address=None,
                          socket_options=None):
        addresses = await resolve(host, port)
        if not addresses:
            raise FetchError(f"Could not resolve {host}.")
        if not self.allow_private and not all(_is_public(a) for a in addresses):
            raise _refused(host)
        last: Exception | None = None
        for address in addresses:
            try:
                return await self.inner.connect_tcp(
                    address, port, timeout=timeout, local_address=local_address,
                    socket_options=socket_options,
                )
            except (httpcore.ConnectError, httpcore.ConnectTimeout) as exc:
                last = exc
        assert last is not None
        raise last

    async def connect_unix_socket(self, path, timeout=None, socket_options=None):
        raise FetchError("A local socket cannot be fetched.")

    async def sleep(self, seconds: float) -> None:
        await self.inner.sleep(seconds)


def _vet_request(allow_private: bool):
    async def vet(request: httpx.Request) -> None:
        host = request.url.host
        try:
            ipaddress.ip_address(host)
            addresses = [host]
        except ValueError:
            addresses = await resolve(host, request.url.port or 0)
        if not allow_private and not all(_is_public(a) for a in addresses):
            raise _refused(host)

    return vet


def guarded_client(*, allow_private: bool = False, **kwargs) -> httpx.AsyncClient:
    """An `httpx.AsyncClient` whose every connection goes to an address the
    SSRF guard accepted, looked up once. Every outbound request made on behalf
    of a person, a model or a stored row is made with one of these.

    Redirects are still followed by hand by the caller (`follow_redirects` is
    forced off) so a caller can drop what must not cross origins; each hop is
    a new connection and is vetted here. The environment's proxy settings are
    not read: through a proxy the name is looked up by the proxy, out of reach
    of the guard."""
    kwargs["follow_redirects"] = False
    kwargs["trust_env"] = False
    client = httpx.AsyncClient(**kwargs)
    transport = client._transport
    if isinstance(transport, httpx.MockTransport):
        # A test's stand-in opens no connection, so nothing would be vetted:
        # the same check runs as each request is sent instead.
        client.event_hooks["request"].append(_vet_request(allow_private))
        return client
    if not isinstance(transport, httpx.AsyncHTTPTransport):  # pragma: no cover
        raise RuntimeError(f"cannot guard a {type(transport).__name__}")
    # httpx builds the connection pool with its default backend and does not
    # take one; the pool reads the attribute for every new connection. Held
    # by `tests/test_fetch_guarded.py`, which fails if a release renames it.
    pool = transport._pool
    if not hasattr(pool, "_network_backend"):  # pragma: no cover - an httpx change
        raise RuntimeError("httpcore's pool has no _network_backend to guard")
    pool._network_backend = _VettedBackend(allow_private)
    return client


async def read_capped(response: httpx.Response, most: int) -> tuple[bytes, bool]:
    """A streamed answer's body, at most `most` bytes: (body, cut)."""
    data = bytearray()
    async for chunk in response.aiter_bytes():
        data += chunk
        if len(data) > most:
            del data[most:]
            return bytes(data), True
    return bytes(data), False


def html_to_text(html: str) -> tuple[str, str]:
    """Reduce a page to (title, text)."""
    title = " ".join(nh3.clean(page_title(html), tags=set()).split())

    body = _without_dropped(html)
    body = _BREAKS.sub("\n", body)
    # nh3 with no allowed tags leaves the text and escapes nothing structural;
    # it is the same sanitiser the rest of the application trusts.
    body = nh3.clean(body, tags=set(), attributes={})

    import html as html_module

    body = html_module.unescape(body)
    lines = [" ".join(line.split()) for line in body.splitlines()]
    # Collapse runs of blank lines, which a stripped page is mostly made of.
    text, blank = [], False
    for line in lines:
        if line:
            text.append(line)
            blank = False
        elif not blank:
            text.append("")
            blank = True

    return title, "\n".join(text).strip()


# What `html_to_markdown` reads a page as, the way the LLeMbas CLI's
# `web_fetch` does with turndown: ATX headings, fenced code, `-` bullets, `_`
# and `**` for emphasis, and these elements dropped with everything in them.
_MD_DROPPED = frozenset(
    {"head", "title", "script", "style", "noscript", "iframe", "svg", "form", "nav", "footer",
     "template"}
)
_MD_BLOCKS = frozenset(
    {
        "p", "div", "section", "article", "main", "header", "aside", "figure",
        "figcaption", "table", "dl", "dd", "dt", "details", "summary", "address",
    }
)
_MD_VOID = frozenset({"br", "hr", "img", "input", "meta", "link", "area", "source", "wbr"})


_TAG_ENDS = (">", " ", "\n", "\t", "\r", "/")


def _element(html: str, lower: str, tag: str) -> str | None:
    """The first `<tag …>…</tag>`, found by searching rather than by a lazy
    regex, which is quadratic on a page of unclosed tags (the CLI's reason)."""
    start = lower.find(f"<{tag}")
    # `<main` must be the whole tag name, not the start of `<mainframe`.
    after = len(tag) + 1
    while start >= 0 and lower[start + after : start + after + 1] not in _TAG_ENDS:
        start = lower.find(f"<{tag}", start + 1)
    if start < 0:
        return None
    end = lower.find(f"</{tag}>", start)
    return None if end < 0 else html[start : end + len(tag) + 3]


class _Markdown(HTMLParser):
    """HTML to markdown, plainly: structure, links and code kept, nothing
    clever. A stack of buffers, so a link or a quote can wrap what it held."""

    def __init__(self, base: str) -> None:
        super().__init__(convert_charrefs=True)
        self.base = base
        self.parts: list[list[str]] = [[]]
        self.links: list[str] = []
        self.lists: list[list] = []  # [ordered, next number]
        self.skip = 0
        self.pre = 0

    def _out(self, text: str) -> None:
        self.parts[-1].append(text)

    def _push(self) -> None:
        self.parts.append([])

    def _pop(self) -> str:
        return "".join(self.parts.pop()) if len(self.parts) > 1 else ""

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if self.skip:
            if tag in _MD_DROPPED and tag not in _MD_VOID:
                self.skip += 1
            return
        if tag in _MD_DROPPED:
            self.skip = 1
            return
        a = dict(attrs)
        if self.pre:
            return
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self._out(f"\n\n{'#' * int(tag[1])} ")
        elif tag in _MD_BLOCKS:
            self._out("\n\n")
        elif tag == "br":
            self._out("\n")
        elif tag == "hr":
            self._out("\n\n---\n\n")
        elif tag == "pre":
            self.pre = 1
            self._out("\n\n```\n")
        elif tag in ("ul", "ol"):
            if not self.lists:
                self._out("\n")
            self.lists.append([tag == "ol", 1])
        elif tag == "li":
            indent = "  " * max(len(self.lists) - 1, 0)
            if self.lists and self.lists[-1][0]:
                marker = f"{self.lists[-1][1]}. "
                self.lists[-1][1] += 1
            else:
                marker = "- "
            self._out(f"\n{indent}{marker}")
        elif tag == "blockquote":
            self._push()
        elif tag == "a":
            self.links.append(a.get("href") or "")
            self._push()
        elif tag in ("strong", "b"):
            self._out("**")
        elif tag in ("em", "i"):
            self._out("_")
        elif tag == "code":
            self._out("`")
        elif tag == "img":
            src = (a.get("src") or "").strip()
            if src and not src.startswith("data:"):
                alt = " ".join((a.get("alt") or "").split())
                self._out(f"![{alt}]({urljoin(self.base, src)})")
        elif tag == "tr":
            self._out("\n")
        elif tag in ("td", "th"):
            self._out(" | ")

    def handle_endtag(self, tag: str) -> None:
        if self.skip:
            if tag in _MD_DROPPED:
                self.skip -= 1
            return
        if self.pre:
            if tag == "pre":
                self.pre = 0
                self._out("\n```\n\n")
            return
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6") or tag in _MD_BLOCKS:
            self._out("\n\n")
        elif tag in ("ul", "ol"):
            if self.lists:
                self.lists.pop()
            self._out("\n\n" if not self.lists else "")
        elif tag == "blockquote":
            inner = _tidy(self._pop())
            if inner:
                quoted = "\n".join(f"> {line}" if line else ">" for line in inner.split("\n"))
                self._out(f"\n\n{quoted}\n\n")
        elif tag == "a":
            text = " ".join(self._pop().split())
            href = (self.links.pop() if self.links else "").strip()
            if text and href and not href.startswith(("#", "javascript:", "mailto:")):
                self._out(f"[{text}]({urljoin(self.base, href)})")
            else:
                self._out(text)
        elif tag in ("strong", "b"):
            self._out("**")
        elif tag in ("em", "i"):
            self._out("_")
        elif tag == "code":
            self._out("`")
        elif tag == "tr":
            self._out(" |")

    def handle_data(self, data: str) -> None:
        if self.skip:
            return
        if self.pre:
            self._out(data)
            return
        text = re.sub(r"\s+", " ", data)
        # A lone space is kept only between two words, never after a break.
        last = self.parts[-1][-1] if self.parts[-1] else "\n"
        if text.strip() or (text and not last.endswith((" ", "\n"))):
            self._out(text)

    def result(self) -> str:
        while len(self.parts) > 1:
            inner = self._pop()
            self._out(inner)
        return _tidy("".join(self.parts[0]))


_LIST_LINE = re.compile(r"\s*(?:- |> |\d+\. )")


def _tidy(text: str) -> str:
    """Trailing spaces off every line outside code, and no more than one blank
    line in a row -- what a stripped page is mostly made of."""
    out, fenced = [], False
    for line in text.split("\n"):
        if line.startswith("```"):
            fenced = not fenced
            out.append(line.strip())
        elif fenced:
            out.append(line.rstrip())
        elif _LIST_LINE.match(line):
            out.append(line.rstrip())  # the indent is the nesting
        else:
            out.append(" ".join(line.split()))
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip()


def html_to_markdown(html: str, base: str = "") -> tuple[str, str]:
    """Reduce a page to (title, markdown), the way the LLeMbas CLI's `web_fetch`
    reads one: `<main>` if there is one, else `<article>`, else the page."""
    title = " ".join(nh3.clean(page_title(html), tags=set()).split())
    import html as html_module

    title = html_module.unescape(title)
    lower = _lower(html)
    body = _element(html, lower, "main") or _element(html, lower, "article") or html
    parser = _Markdown(base)
    parser.feed(body)
    parser.close()
    return title, parser.result()


async def fetch(url: str, *, allow_private: bool = False, markdown: bool = False) -> Fetched:
    """Retrieve a page and reduce it to text -- or, with `markdown`, to
    markdown, which is what a model reading it is given (`web_fetch`).

    Redirects are followed by hand so every hop can be checked. httpx's own
    following would validate the first address and then happily land on
    localhost.
    """
    current = check_address(url, allow_private=allow_private)

    try:
        async with asyncio.timeout(DEADLINE), guarded_client(
            allow_private=allow_private, timeout=TIMEOUT, headers={"User-Agent": USER_AGENT}
        ) as client:
            for _ in range(MAX_REDIRECTS + 1):
                async with client.stream("GET", current) as response:
                    if response.is_redirect:
                        location = response.headers.get("location", "")
                        if not location:
                            raise FetchError("That page redirected to nowhere.")
                        current = check_address(
                            str(response.url.join(location)), allow_private=allow_private
                        )
                        continue

                    if response.status_code >= 400:
                        raise FetchError(
                            f"{current} returned HTTP {response.status_code}."
                        )
                    payload, _cut = await read_capped(response, MAX_PAGE_BYTES)
                    break
            else:
                raise FetchError("That page redirected too many times.")
    except TimeoutError as exc:
        raise FetchError(f"{current} did not answer within {int(DEADLINE)} seconds.") from exc
    except httpx.RequestError as exc:
        raise FetchError(transport.said(exc, current)) from exc

    content_type = response.headers.get("content-type", "")

    bare = content_type.split(";")[0].strip().lower()
    if "html" in content_type or payload[:512].lstrip()[:1] == b"<":
        decoded = payload.decode(response.encoding or "utf-8", "replace")
        if markdown:
            title, text = html_to_markdown(decoded, current)
        else:
            title, text = html_to_text(decoded)
    elif (
        content_type.startswith("text/")
        or not content_type
        or bare in _TEXTUAL
        or bare.endswith(("+json", "+xml"))
    ):
        title, text = "", payload.decode(response.encoding or "utf-8", "replace")
    else:
        raise FetchError(
            f"That address is {content_type or 'not text'}, which cannot be saved "
            "as a page. Attach it as a file instead."
        )

    truncated = len(text) > MAX_TEXT_CHARS
    if not text.strip():
        raise FetchError(
            "Nothing readable was found at that address. It may be a page that "
            "builds itself with JavaScript, which this cannot run."
        )

    return Fetched(
        url=current,
        title=title or urlparse(current).netloc or current,
        text=text[:MAX_TEXT_CHARS],
        truncated=truncated,
    )


__all__ = [
    "FetchError",
    "Fetched",
    "check_address",
    "check_url",
    "fetch",
    "guarded_client",
    "html_to_markdown",
    "html_to_text",
    "read_capped",
    "resolve",
]
