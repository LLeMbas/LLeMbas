"""The guarded client connects only where the guard said
(`services/fetch.py` `guarded_client`).

A name is looked up once, where the connection is made, and the connection
goes to the address that was vetted -- so a name that answers "public" to a
check and "the router" a moment later (DNS rebinding) never reaches the
router. Nothing here leaves the machine: the resolver is a stand-in and the
network is a fake stream that answers what each test gives it.
"""

from __future__ import annotations

import asyncio
import inspect
import re

import httpcore
import pytest

from lembas.services import fetch as fetch_service
from lembas.services.fetch import FetchError

PUBLIC = "93.184.216.34"
PRIVATE = "172.16.1.5"


class FakeStream(httpcore.AsyncNetworkStream):
    def __init__(self, answer: bytes, *, slow: float = 0.0):
        self.answer = answer
        self.sent = bytearray()
        self.slow = slow

    async def read(self, max_bytes, timeout=None):
        if self.slow:
            await asyncio.sleep(self.slow)
            return b"x" if self.answer else b""
        piece, self.answer = self.answer[:max_bytes], self.answer[max_bytes:]
        return piece

    async def write(self, buffer, timeout=None):
        self.sent += buffer

    async def aclose(self):
        pass

    async def start_tls(self, ssl_context, server_hostname=None, timeout=None):
        raise AssertionError("no TLS in these tests")

    def get_extra_info(self, info):
        return None


class Net:
    """The stand-in resolver and network: `names` maps a host to a list of
    answers given in turn (the last repeats); `pages` maps an address to what
    a connection there answers."""

    def __init__(self, monkeypatch, names, pages=None, *, slow=0.0):
        self.names = {host: list(answers) for host, answers in names.items()}
        self.pages = pages or {}
        self.lookups: list[str] = []
        self.connects: list[tuple[str, int]] = []
        self.streams: list[FakeStream] = []
        self.slow = slow

        async def resolve(host, port):
            self.lookups.append(host)
            answers = self.names[host]
            return answers.pop(0) if len(answers) > 1 else answers[0]

        async def connect_tcp(_backend, host, port, **_kwargs):
            self.connects.append((host, port))
            stream = FakeStream(self.pages.get(host, _ok(b"ok")), slow=self.slow)
            self.streams.append(stream)
            return stream

        monkeypatch.setattr(fetch_service, "resolve", resolve)
        from httpcore._backends.auto import AutoBackend

        monkeypatch.setattr(AutoBackend, "connect_tcp", connect_tcp)


def _ok(body: bytes, kind: bytes = b"text/plain") -> bytes:
    return (b"HTTP/1.1 200 OK\r\nContent-Type: " + kind + b"\r\nContent-Length: "
            + str(len(body)).encode() + b"\r\n\r\n" + body)


def _redirect(to: str) -> bytes:
    return (b"HTTP/1.1 302 Found\r\nLocation: " + to.encode()
            + b"\r\nContent-Length: 0\r\n\r\n")


async def test_a_name_is_connected_to_at_the_address_that_was_vetted(monkeypatch):
    net = Net(monkeypatch, {"site.test": [[PUBLIC]]}, {PUBLIC: _ok(b"hello there")})
    page = await fetch_service.fetch("http://site.test/a")
    assert page.text == "hello there"
    assert net.connects == [(PUBLIC, 80)]
    # The name goes in Host, as the URL said; the address only to the socket.
    assert b"Host: site.test\r\n" in bytes(net.streams[0].sent)


async def test_a_name_that_answers_public_then_private_never_reaches_the_private_one(
    monkeypatch,
):
    """Rebinding: the early check (a form's) saw a public address; the
    connection looks again and sees the router."""
    calls = []

    def getaddrinfo(host, *args, **kwargs):
        calls.append(host)
        return [(2, 1, 6, "", (PUBLIC, 80))]

    monkeypatch.setattr("socket.getaddrinfo", getaddrinfo)
    assert fetch_service.check_url("http://rebind.test/")  # the early answer: public
    net = Net(monkeypatch, {"rebind.test": [[PRIVATE]]})
    with pytest.raises(FetchError, match="private or local"):
        await fetch_service.fetch("http://rebind.test/")
    assert net.connects == []  # not one connection was opened


async def test_every_address_is_vetted_not_any(monkeypatch):
    net = Net(monkeypatch, {"mixed.test": [[PUBLIC, PRIVATE]]})
    with pytest.raises(FetchError, match="private or local"):
        await fetch_service.fetch("http://mixed.test/")
    assert net.connects == []


async def test_the_answer_is_not_remembered_between_connections(monkeypatch):
    net = Net(monkeypatch, {"flip.test": [[PUBLIC], [PRIVATE]]},
              {PUBLIC: _ok(b"first")})
    assert (await fetch_service.fetch("http://flip.test/")).text == "first"
    with pytest.raises(FetchError, match="private or local"):
        await fetch_service.fetch("http://flip.test/")
    assert net.connects == [(PUBLIC, 80)]


async def test_a_redirect_is_vetted_at_its_own_connection(monkeypatch):
    net = Net(
        monkeypatch,
        {"start.test": [[PUBLIC]], "inside.test": [[PRIVATE]]},
        {PUBLIC: _redirect("http://inside.test/admin")},
    )
    with pytest.raises(FetchError, match="inside.test resolves to a private"):
        await fetch_service.fetch("http://start.test/")
    assert net.lookups == ["start.test", "inside.test"]
    assert net.connects == [(PUBLIC, 80)]


async def test_an_address_written_as_a_literal_is_refused_before_any_lookup(monkeypatch):
    net = Net(monkeypatch, {})
    for url in ("http://127.0.0.1/", "http://[::1]/", "http://169.254.169.254/latest"):
        with pytest.raises(FetchError, match="private or local"):
            await fetch_service.fetch(url)
    assert net.lookups == [] and net.connects == []


async def test_private_addresses_where_an_administrator_allowed_them(monkeypatch):
    net = Net(monkeypatch, {"nas.test": [[PRIVATE]]}, {PRIVATE: _ok(b"inside")})
    page = await fetch_service.fetch("http://nas.test/", allow_private=True)
    assert page.text == "inside" and net.connects == [(PRIVATE, 80)]


async def test_a_body_is_read_to_its_cap_and_no_further(monkeypatch):
    monkeypatch.setattr(fetch_service, "MAX_PAGE_BYTES", 1000)
    Net(monkeypatch, {"big.test": [[PUBLIC]]}, {PUBLIC: _ok(b"a" * 50_000)})
    page = await fetch_service.fetch("http://big.test/")
    assert len(page.text) == 1000


async def test_a_trickle_meets_the_deadline(monkeypatch):
    """A server sending a byte now and then never meets the per-read time
    limit; the whole fetch has one of its own."""
    monkeypatch.setattr(fetch_service, "DEADLINE", 0.3)
    Net(monkeypatch, {"slow.test": [[PUBLIC]]}, slow=0.05)
    with pytest.raises(FetchError, match="did not answer within"):
        await fetch_service.fetch("http://slow.test/")


async def test_the_monitor_and_the_custom_tools_go_the_same_way(monkeypatch):
    from lembas.services.schedule import monitor

    Net(monkeypatch, {"watch.test": [[PRIVATE]]})
    with pytest.raises(monitor.WatchError, match="private or local"):
        await monitor.fetch_url("http://watch.test/")

    from lembas.services import custom_tools

    Net(monkeypatch, {"tool.test": [[PUBLIC]], "inside.test": [[PRIVATE]]},
        {PUBLIC: _redirect("http://inside.test/")})
    spec = custom_tools.HttpSpec(slug="t", label="T", method="GET",
                                 url_template="http://tool.test/x")
    outcome = await custom_tools.call(spec, {})
    assert "private or local" in outcome.content


async def test_a_custom_tool_drops_credentials_at_another_origin(monkeypatch):
    from lembas.services import custom_tools

    net = Net(monkeypatch, {"tool.test": [[PUBLIC]], "other.test": ["8.8.8.8"]},
              {PUBLIC: _redirect("http://other.test/y"), "8.8.8.8": _ok(b"done")})
    net.names["other.test"] = [["8.8.8.8"]]
    spec = custom_tools.HttpSpec(
        slug="t", label="T", method="GET", url_template="http://tool.test/x",
        headers={"X-Api-Key": "typed-in", "X-Plain": "kept"},
        secret="s3cret", secret_placement="bearer",
    )
    outcome = await custom_tools.call(spec, {})
    assert outcome.content == "done"
    second = bytes(net.streams[1].sent)
    assert b"s3cret" not in second and b"typed-in" not in second
    assert b"X-Plain: kept" in second


def test_the_pool_still_has_the_attribute_the_guard_sets():
    client = fetch_service.guarded_client()
    backend = client._transport._pool._network_backend
    assert isinstance(backend, fetch_service._VettedBackend)
    assert client.follow_redirects is False and client.trust_env is False
    asyncio.run(client.aclose())


CALL_SITES = [
    "lembas.services.fetch",
    "lembas.services.push",
    "lembas.services.custom_tools",
    "lembas.services.schedule.monitor",
    "lembas.services.mcp.oauth",
    "lembas.services.mcp.client",
    "lembas.services.media.dashscope",
    "lembas.services.pyodide_files",
]


@pytest.mark.parametrize("name", CALL_SITES)
def test_every_call_site_uses_the_guarded_client(name):
    import importlib

    source = inspect.getsource(importlib.import_module(name))
    assert "guarded_client(" in source
    # No request goes out on a client of its own. The exceptions: the guarded
    # client itself, and the call to a connection's own endpoint, an address
    # an administrator typed.
    plain = re.findall(r"httpx\.AsyncClient\(", source)
    allowed = 1 if name.endswith(("dashscope", "services.fetch")) else 0
    assert len(plain) <= allowed, name
    assert "check_url(" not in source.replace("def check_url(", ""), name
