"""How much a request may send, decided before anything reads it.

FastAPI reads a body -- parses a form, spools a multipart upload to disk,
decodes JSON -- *before* a route's dependencies run, so before anybody is
known to be signed in. Without a ceiling here, anybody who can reach the
port can have the server write gigabytes to its temporary directory, or hold
a JSON document of any size in memory, on a route that would then have
answered 401.

One ASGI middleware, outermost (`main.create_app`), gives every request a
ceiling chosen by its path (`ceiling`), from the limits the features already
have:

=====================  ===================================================
the sign-in doors       `SMALLEST`: sign in, register, first run, invites,
                        the device code flow -- what needs no account
a sealed answer         a `python` call's answer: its files, base64, at the
                        frame's own limits, and its output
an upload               the feature's own limit for one file, plus `SLACK`
                        for the form around it: attachments, audio, a
                        memory or administrator's export, a picture
an upload to the tree   the explorer's per-file limit (an administrator's,
                        `tree_upload_mb`) or a linked computer's, per
                        request -- several files at once share it
a backup to restore     `BACKUP_BYTES`, explicit: it holds everybody's files
`/v1` replies           `V1_BYTES`, sized for pictures sent as base64
an editor's save        a text at the editor's limit, written as JSON
everything else         `FORM`: JSON and forms
=====================  ===================================================

Enforced twice: a `Content-Length` over the ceiling is answered at once and
the body is never read; a body without one (chunked), or one longer than it
said, is counted as it arrives and cut off at the ceiling. Either way the
answer is **413** with one sentence. Nothing is buffered here: an upload is
passed on piece by piece as it comes, as before.

`deploy/nginx-vhost.conf` sets `client_max_body_size` to `LARGEST`, so a
proxy in front refuses only what this would refuse anyway.
"""

from __future__ import annotations

import json
import re
import time
from collections.abc import Awaitable, Callable

from lembas.web.i18n import N_, t

KB = 1024
MB = 1024 * 1024
GB = 1024 * MB

# What needs no account: a sign-in form, an invitation, a device asking for a code.
SMALLEST = 64 * KB
# JSON and forms. A prompt, a skill or a note is tens of kilobytes; a form
# saving one is a few times that at most, encoded.
FORM = 4 * MB
# The form around a file: its multipart headers and the form's other fields.
SLACK = 1 * MB
# A backup holds the databases and every file anybody uploaded, so its ceiling
# is a number of its own and not any feature's: the largest the explorer's
# per-file limit may be set to.
BACKUP_BYTES = 100 * GB
# The most `tree_upload_mb` may be (`settings_store.extraction`).
TREE_UPLOAD_MAX_MB = 102_400
# `/v1` replies take pictures inline, base64: this many at the attachment limit.
V1_PICTURES = 4
# The largest ceiling there is: what nginx's `client_max_body_size` is set to.
LARGEST = max(BACKUP_BYTES, TREE_UPLOAD_MAX_MB * MB + SLACK)

TOO_LARGE = N_("This request is larger than %(size)s, the most this address takes.")


def _size(n: int) -> str:
    for unit, step in (("GB", GB), ("MB", MB), ("KB", KB)):
        if n >= step:
            value = n / step
            return f"{value:.0f} {unit}" if value == int(value) else f"{value:.1f} {unit}"
    return f"{n} B"


# --- The ceilings ------------------------------------------------------------------
# Each reads the number the feature itself enforces, so the two cannot drift.

def _attachment() -> int:
    from lembas.services import files as files_service

    return files_service.limits().max_upload_bytes + SLACK


def _audio() -> int:
    from lembas.api.audio import MAX_AUDIO_BYTES

    return MAX_AUDIO_BYTES + SLACK


def _memory_export() -> int:
    from lembas.services import export_format

    return export_format.MAX_FILE[export_format.KIND_MEMORY] + SLACK


def _admin_export() -> int:
    from lembas.services import export_format

    return export_format.MAX_FILE[export_format.KIND_ADMIN] + SLACK


_tree: tuple[float, int] | None = None


def _tree_upload() -> int:
    """The explorer's per-file limit, an administrator's setting: read at most
    once a minute, so a change reaches every worker soon without a query for
    every upload."""
    global _tree
    now = time.monotonic()
    if _tree is not None and now - _tree[0] < 60:
        return _tree[1]
    try:
        from lembas.db.session import session_scope
        from lembas.services import settings_store

        with session_scope() as db:
            mb = int(settings_store.extraction(db)["tree_upload_mb"])
    except Exception:  # an unreadable setting is not a reason to refuse uploads
        mb = TREE_UPLOAD_MAX_MB
    _tree = (now, mb * MB + SLACK)
    return _tree[1]


def _device_upload() -> int:
    from lembas.services import device_files

    return device_files.WRITE_MAX_BYTES + SLACK


def _editor() -> int:
    """A text at the editor's limit, as JSON: an escape is at most six bytes
    for one (`\\u0001`)."""
    from lembas.services import device_files, file_ui

    return 6 * max(file_ui.EDIT_MAX, device_files.TEXT_MAX_BYTES) + 64 * KB


def _python_answer() -> int:
    """What the sealed frame may send back (`api/pyodide.frame_limits`): its
    files as base64, and three outputs of up to four bytes a character."""
    from lembas.api.pyodide import frame_limits

    limits = frame_limits()
    return limits["files_bytes"] * 4 // 3 + 3 * 4 * limits["output_chars"] + 64 * KB


def _v1() -> int:
    from lembas.services import files as files_service

    return V1_PICTURES * files_service.limits().max_upload_bytes * 4 // 3 + FORM


def _backup() -> int:
    return BACKUP_BYTES


def _smallest() -> int:
    return SMALLEST


def _form() -> int:
    return FORM


_ID = r"[^/]+"
# First match wins. A pattern is matched against the whole path; the ceiling
# is the name of the function above that says it, looked up when it is asked.
RULES: tuple[tuple[re.Pattern[str], str], ...] = tuple(
    (re.compile(pattern), rule)
    for pattern, rule in (
        # Without an account.
        (r"/auth/.*|/setup|/invite/.*|/api/device/(code|token)", "_smallest"),
        # A backup to restore.
        (r"/admin/backups/restore", "_backup"),
        # Uploads to the tree: the explorer's, and a linked computer's.
        (r"/files/upload|/api/v2/files/upload", "_tree_upload"),
        (rf"/files/device/{_ID}/upload|/api/v2/devices/{_ID}/fs/upload", "_device_upload"),
        # One file, at its feature's limit.
        (r"/api/files|/api/v2/attachments", "_attachment"),
        (r"/api/audio/.*|/v1/audio/transcriptions", "_audio"),
        (r"/api/memories/import", "_memory_export"),
        (r"/admin/import/file", "_admin_export"),
        (rf"/admin/models/{_ID}/image|/admin/general/logo", "_attachment"),
        # The answer of a `python` call.
        (rf"/chat/{_ID}/page/answer|/api/v2/chats/{_ID}/page/answer", "_python_answer"),
        # A text saved from an editor, and what an MCP client writes.
        (
            rf"/files/save|/api/v2/files/content|/files/device/{_ID}/save"
            rf"|/api/v2/devices/{_ID}/fs/content|/api/v2/editor|/v1/lembas/editor|/mcp",
            "_editor",
        ),
        # Replies with pictures inline.
        (r"/v1/.*", "_v1"),
    )
)


def ceiling(path: str) -> int:
    for pattern, rule in RULES:
        if pattern.fullmatch(path):
            return globals()[rule]()
    return _form()


# --- The middleware ----------------------------------------------------------------
class _TooLarge(Exception):
    pass


Scope = dict
Message = dict
Receive = Callable[[], Awaitable[Message]]
Send = Callable[[Message], Awaitable[None]]


def _answer(scope: Scope, most: int) -> tuple[bytes, bytes]:
    """The 413's body and media type: OpenAI's error shape on `/v1`, the
    API's `detail` elsewhere."""
    sentence = t(TOO_LARGE, size=_size(most))
    if scope.get("path", "").startswith("/v1/"):
        body = {"error": {"message": sentence, "type": "invalid_request_error", "code": 413}}
    else:
        body = {"detail": sentence}
    return json.dumps(body).encode("utf-8"), b"application/json"


async def _refuse(scope: Scope, send: Send, most: int) -> None:
    body, kind = _answer(scope, most)
    await send(
        {
            "type": "http.response.start",
            "status": 413,
            "headers": [
                (b"content-type", kind),
                (b"content-length", str(len(body)).encode("ascii")),
                (b"x-content-type-options", b"nosniff"),
                # The rest of the body is not read; the client must not send
                # the next request on this connection after it.
                (b"connection", b"close"),
            ],
        }
    )
    await send({"type": "http.response.body", "body": body})


class BodyLimitMiddleware:
    def __init__(self, app) -> None:
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        most = ceiling(scope.get("path", ""))
        declared = None
        for name, value in scope.get("headers") or ():
            if name == b"content-length":
                declared = value
                break
        if declared is not None and declared.isdigit() and int(declared) > most:
            await _refuse(scope, send, most)
            return

        received = 0
        over = False
        started = False

        async def counted() -> Message:
            nonlocal received, over
            message = await receive()
            if message["type"] == "http.request":
                received += len(message.get("body", b""))
                if received > most:
                    over = True
                    raise _TooLarge
            return message

        async def guarded(message: Message) -> None:
            nonlocal started
            # Whatever the application makes of a body cut off -- a 400 from
            # the parser, an error page -- the answer is the 413.
            if over:
                return
            if message["type"] == "http.response.start":
                started = True
            await send(message)

        try:
            await self.app(scope, counted, guarded)
        except _TooLarge:
            pass
        except Exception:
            if not over:
                raise
        if over and not started:
            await _refuse(scope, send, most)


__all__ = ["LARGEST", "BodyLimitMiddleware", "ceiling"]
