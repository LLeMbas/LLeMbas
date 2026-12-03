"""The browser half of the `python` tool: a chat's open page runs it in Pyodide.

The protocol is `services/pages.py`'s: a page **announces** itself while it can
run Python (and again as a heartbeat), **withdraws** when it closes, **takes**
the next call by long poll and **answers** it. Every route is the cookie's door
and checks that the chat is the caller's own -- a page can only ever run code
for, and hand results to, a chat of the person whose browser it is.

Offered only when an administrator has switched it on (`pyodide_enabled`, off
by default) **and** Pyodide has been fetched and verified into the data
directory (`services/pyodide_files.py`, `available()`). Pyodide is CPython in
WebAssembly, run in a worker in the person's browser: nothing runs on this
machine, and the code sees only the files the tool hands it.

**The code runs in a sealed frame, not on the chat's page**
(`GET /python/frame`, `security/sealed.runner_policy`). A model wrote it, and
Pyodide hands Python everything a script has (`import js`): in a worker of
this application's own origin that is the person's session -- their chats,
their settings, a new API token. So the worker is made inside a document
with an origin of its own (`sandbox allow-scripts`, no `allow-same-origin`):
no cookie reaches it, this application is another site to it, and its policy
lets it ask for nothing but Pyodide's own files. The page hands it the code
and the bytes of the files the tool named, and reads back one answer, by
`postMessage` (`js/python-sandbox.js`, `js/python-frame.js`). The same frame
runs a `.py` file's Run button.

`GET /vendor/pyodide/<version>/<name>` serves those files, and only those: a
name the lock lists, of the pinned version, once it is verified. Public like
`/static/`, because nothing in it is anybody's -- it is a release of somebody
else's software, byte for byte -- and readable from any origin
(`Access-Control-Allow-Origin: *`), because the sealed frame that loads them
has none, and they are sent no cookie.
"""

from __future__ import annotations

import base64
import hashlib
import json
import re
from functools import lru_cache

from fastapi import APIRouter, Body, HTTPException, Request, status
from fastapi.responses import FileResponse, HTMLResponse, JSONResponse, Response

from lembas.api.deps import Db, RequiredUser
from lembas.db.models import Chat
from lembas.services import pages, pyodide_files, settings_store
from lembas.web.i18n import t

router = APIRouter(tags=["pyodide"])

TAKE_SECONDS = 25.0
# What each file is, said explicitly: a module must be `text/javascript` for
# the browser to import it, and WebAssembly `application/wasm` to be compiled
# while it streams.
MEDIA_TYPES = {
    ".js": "text/javascript; charset=utf-8",
    ".mjs": "text/javascript; charset=utf-8",
    ".wasm": "application/wasm",
    ".zip": "application/zip",
    ".json": "application/json",
}


def available() -> bool:
    """Whether Pyodide is on this server, fetched and verified."""
    return pyodide_files.available()


def index_url() -> str:
    """Where the runner loads Pyodide from: this server, the pinned version."""
    return f"/vendor/pyodide/{pyodide_files.version()}/"


@router.get("/vendor/pyodide/{version}/{name}")
async def pyodide_file(version: str, name: str) -> Response:
    found = pyodide_files.path_of(name) if version == pyodide_files.version() else None
    if found is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND)
    suffix = "." + name.rsplit(".", 1)[-1]
    return FileResponse(
        found,
        media_type=MEDIA_TYPES.get(suffix, "application/octet-stream"),
        headers={
            "X-Content-Type-Options": "nosniff",
            # The version is in the address, so a file under it never changes.
            "Cache-Control": "public, max-age=31536000, immutable",
            # The sealed frame is an opaque origin: to it these are another
            # site's files, read without credentials.
            "Access-Control-Allow-Origin": "*",
            "Cross-Origin-Resource-Policy": "cross-origin",
        },
    )


# --- The sealed frame ----------------------------------------------------------------
FRAME_PATH = "/python/frame"
# The most the frame passes on, whatever the code says: the ceilings of both
# uses (the tool cuts further, to the limits of its call).
FRAME_OUTPUT_CHARS = 1_000_000
FRAME_CODE_CHARS = 1_000_000
FRAME_FILES = 4  # times one file's limit, for everything one call saves

_FRAME = """<!doctype html>
<html><head><meta charset="utf-8"><title></title></head>
<body>
<script type="application/json" id="config">/*CONFIG*/</script>
<script>/*SCRIPT*/</script>
</body></html>
"""
_ORIGIN = re.compile(r"^https?://[A-Za-z0-9.\-]+(:\d{1,5})?$|^https?://\[[0-9A-Fa-f:.]+\](:\d{1,5})?$")


def frame_limits() -> dict[str, int]:
    from lembas.services.tools import files as file_tools

    return {
        "output_chars": FRAME_OUTPUT_CHARS,
        "code_chars": FRAME_CODE_CHARS,
        "file_bytes": file_tools.PYTHON_FILE_BYTES,
        "files_bytes": file_tools.PYTHON_FILE_BYTES * FRAME_FILES,
    }


@lru_cache(maxsize=4)
def _frame_scripts(stamp: tuple) -> tuple[str, str, str]:
    """The frame's own script, its hash for the policy, and the worker's text."""
    from lembas.web.templating import STATIC_DIR

    script = (STATIC_DIR / "js" / "python-frame.js").read_text(encoding="utf-8")
    script = script.replace("</script", "<\\/script")
    worker = (STATIC_DIR / "js" / "python-worker.js").read_text(encoding="utf-8")
    digest = base64.b64encode(hashlib.sha256(script.encode("utf-8")).digest()).decode("ascii")
    return script, f"sha256-{digest}", worker


def _stamp() -> tuple:
    from lembas.web.templating import STATIC_DIR

    return tuple(
        (STATIC_DIR / "js" / name).stat().st_mtime_ns
        for name in ("python-frame.js", "python-worker.js")
    )


def frame_origin(request: Request) -> str:
    """This instance as the browser reached it, for the frame's policy to
    name Pyodide's address by. Anything that is not plainly an origin is
    refused: it goes into a header."""
    from lembas.api.devices import public_base

    origin = public_base(request)
    if not _ORIGIN.fullmatch(origin):
        raise HTTPException(status.HTTP_400_BAD_REQUEST)
    return origin


@router.get(FRAME_PATH)
async def python_frame(request: Request, db: Db, user: RequiredUser) -> Response:
    """The document Python runs in: sealed, and holding nothing of anybody's.

    The same for every chat and every person -- the code and the files come
    by message from the page that frames it. Served only where Python is
    switched on and Pyodide is here."""
    if not (enabled(db) and available()):
        raise HTTPException(status.HTTP_409_CONFLICT, t("Python is not switched on here."))
    from lembas.security import sealed

    origin = frame_origin(request)
    script, script_hash, worker = _frame_scripts(_stamp())
    config = json.dumps(
        {"index": origin + index_url(), "worker": worker, "limits": frame_limits()}
    ).replace("<", "\\u003c")
    document = _FRAME.replace("/*CONFIG*/", config).replace("/*SCRIPT*/", script)
    return HTMLResponse(
        document, headers=sealed.runner_headers(origin, index_url(), script_hash)
    )


def enabled(db) -> bool:
    return bool(settings_store.get_group(db, settings_store.GENERAL).get("pyodide_enabled"))


def offered(db, chat: Chat | None) -> bool:
    """Whether a chat page should load the runner."""
    return chat is not None and chat.kind != "agent" and enabled(db) and available()


def _chat(db, user, chat_id: str) -> Chat:
    chat = db.get(Chat, chat_id)
    if chat is None or chat.user_id != user.id:
        raise HTTPException(status.HTTP_404_NOT_FOUND, t("That chat no longer exists."))
    if not offered(db, chat):
        raise HTTPException(status.HTTP_409_CONFLICT, t("Python is not switched on here."))
    return chat


def _page_id(body: dict) -> str:
    page_id = str(body.get("page_id") or "")
    if not (8 <= len(page_id) <= 64) or not page_id.replace("-", "").isalnum():
        raise HTTPException(status.HTTP_400_BAD_REQUEST)
    return page_id


@router.post("/chat/{chat_id}/page/announce")
async def announce(db: Db, user: RequiredUser, chat_id: str, body: dict = Body(...)) -> Response:
    chat = _chat(db, user, chat_id)
    pages.announce(chat.id, _page_id(body), {"python"})
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.post("/chat/{chat_id}/page/withdraw")
async def withdraw(db: Db, user: RequiredUser, chat_id: str, body: dict = Body(...)) -> Response:
    chat = db.get(Chat, chat_id)
    if chat is not None and chat.user_id == user.id:
        pages.withdraw(chat.id, _page_id(body))
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.get("/chat/{chat_id}/page/take")
async def take(db: Db, user: RequiredUser, chat_id: str, page: str) -> Response:
    chat = _chat(db, user, chat_id)
    page_id = _page_id({"page_id": page})
    chat_id = chat.id
    # Not holding the request's database session across the wait.
    db.close()
    return await take_response(chat_id, page_id)


async def take_response(chat_id: str, page_id: str) -> Response:
    """A page's long poll, answered: the call (200), nothing yet (204), or
    **410** for a page the registry does not know -- it announces again and
    waits a moment, rather than asking again at once. Shared with `/api/v2`."""
    try:
        request = await pages.take(chat_id, page_id, timeout=TAKE_SECONDS)
    except pages.UnknownPage:
        return Response(status_code=status.HTTP_410_GONE)
    if request is None:
        return Response(status_code=status.HTTP_204_NO_CONTENT)
    return JSONResponse(request, headers={"Cache-Control": "no-store"})


@router.post("/chat/{chat_id}/page/answer")
async def answer(db: Db, user: RequiredUser, chat_id: str, body: dict = Body(...)) -> Response:
    chat = _chat(db, user, chat_id)
    result = body.get("result") if isinstance(body.get("result"), dict) else {}
    taken = pages.answer(chat.id, _page_id(body), str(body.get("call_id") or ""), result)
    return Response(status_code=status.HTTP_204_NO_CONTENT if taken else status.HTTP_404_NOT_FOUND)


def python_runner(chat: Chat | None) -> bool:
    """For the chat page's template: load the runner here?"""
    if chat is None or not available():
        return False
    from lembas.db.session import session_scope

    try:
        with session_scope() as db:
            return offered(db, chat)
    except Exception:  # a page must render even when this cannot be read
        return False


def _register() -> None:
    from lembas.web.templating import templates

    templates.env.globals["python_runner"] = python_runner
    templates.env.globals["pyodide_index_url"] = index_url
    templates.env.globals["python_frame_src"] = lambda: FRAME_PATH
    templates.env.globals["python_frame_limits"] = frame_limits


_register()

__all__ = [
    "FRAME_PATH",
    "available",
    "enabled",
    "frame_limits",
    "index_url",
    "offered",
    "python_runner",
    "router",
]
