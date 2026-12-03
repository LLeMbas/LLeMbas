"""How much a request may send is decided before anything reads it
(`security/body_limit.py`).

Each class of route is tried twice past its ceiling -- once saying its
length, once chunked without one -- and once within it. The ceilings are
made small here so that nothing large is sent; what they are in truth is
held separately, against the limits they are derived from.
"""

from __future__ import annotations

import asyncio
import re
from pathlib import Path

import pytest

from lembas.security import body_limit

# One path of each class, and the function that names its ceiling.
CLASSES = [
    ("/auth/login", "_smallest"),
    ("/invite/abc", "_smallest"),
    ("/api/device/code", "_smallest"),
    ("/admin/backups/restore", "_backup"),
    ("/files/upload", "_tree_upload"),
    ("/api/v2/files/upload", "_tree_upload"),
    ("/files/device/t1/upload", "_device_upload"),
    ("/api/v2/devices/t1/fs/upload", "_device_upload"),
    ("/api/files", "_attachment"),
    ("/api/v2/attachments", "_attachment"),
    ("/admin/models/m1/image", "_attachment"),
    ("/api/audio/transcribe", "_audio"),
    ("/v1/audio/transcriptions", "_audio"),
    ("/api/memories/import", "_memory_export"),
    ("/admin/import/file", "_admin_export"),
    ("/chat/c1/page/answer", "_python_answer"),
    ("/api/v2/chats/c1/page/answer", "_python_answer"),
    ("/files/save", "_editor"),
    ("/api/v2/files/content", "_editor"),
    ("/mcp", "_editor"),
    ("/v1/chat/completions", "_v1"),
    ("/v1/embeddings", "_v1"),
    ("/settings/profile", "_form"),
    ("/api/v2/chats", "_form"),
    ("/admin/general", "_form"),
]
SMALL = 1000


@pytest.fixture
def small(monkeypatch):
    for name in {rule for _, rule in CLASSES}:
        monkeypatch.setattr(body_limit, name, lambda: SMALL)


@pytest.mark.parametrize("path,rule", CLASSES)
def test_each_path_falls_in_its_class(path, rule):
    names = [r for pattern, r in body_limit.RULES if pattern.fullmatch(path)]
    assert (names[0] if names else "_form") == rule


@pytest.mark.parametrize("path,_rule", CLASSES)
def test_a_declared_length_past_the_ceiling_is_refused_unread(client, small, path, _rule):
    response = client.post(path, content=b"x" * (SMALL + 1),
                           headers={"content-type": "application/x-www-form-urlencoded"})
    assert response.status_code == 413
    sentence = "This request is larger than 1000 B, the most this address takes."
    if path.startswith("/v1/"):
        assert response.json()["error"]["message"] == sentence
    else:
        assert response.json()["detail"] == sentence


@pytest.mark.parametrize("path,_rule", CLASSES)
def test_a_body_without_a_length_is_counted_and_refused(small, path, _rule):
    """Chunked, so nothing declares a length: the class's ceiling is reached
    by counting. Driven at the middleware with the path, because a route that
    asks who is calling before it reads would answer 401 without reading."""
    seen, sent = _run([b"x" * 400] * 3, path=path)
    assert sum(len(m["body"]) for m in seen) <= SMALL
    assert sent[0]["status"] == 413


@pytest.mark.parametrize("path", ["/auth/login", "/files/upload", "/api/files"])
def test_through_the_application_a_chunked_body_is_cut_off(client, small, path):
    """Routes whose form is parsed before anybody is known."""
    def pieces():
        for _ in range(3):
            yield b"x" * 400

    response = client.post(path, content=pieces(),
                           headers={"content-type": "application/x-www-form-urlencoded"})
    assert "content-length" not in response.request.headers
    assert response.status_code == 413


@pytest.mark.parametrize("path,_rule", CLASSES)
def test_within_the_ceiling_the_route_answers(client, small, path, _rule):
    response = client.post(path, content=b"x" * (SMALL - 1),
                           headers={"content-type": "application/x-www-form-urlencoded"})
    assert response.status_code != 413


def test_a_multipart_upload_past_the_ceiling_is_refused_whoever_sends_it(client, small):
    """The case the middleware is for: FastAPI would spool this to disk before
    it asked who sent it."""
    response = client.post("/files/upload", files={"files": ("a.bin", b"y" * 5000)})
    assert response.status_code == 413


# --- The middleware itself, without the application -------------------------------
def _run(chunks, *, declared=None, most=100, path=None):
    seen = []

    async def inner(scope, receive, send):
        while True:
            message = await receive()
            seen.append(message)
            if not message.get("more_body"):
                break
        await send({"type": "http.response.start", "status": 400, "headers": []})
        await send({"type": "http.response.body", "body": b"parser said no"})

    sent = []

    async def main():
        queue = [
            {"type": "http.request", "body": c, "more_body": i < len(chunks) - 1}
            for i, c in enumerate(chunks)
        ]

        async def receive():
            return queue.pop(0)

        async def send(message):
            sent.append(message)

        headers = [] if declared is None else [(b"content-length", str(declared).encode())]
        scope = {"type": "http", "path": path or "/x", "method": "POST", "headers": headers}
        original = body_limit.ceiling
        if path is None:
            body_limit.ceiling = lambda _path: most
        try:
            await body_limit.BodyLimitMiddleware(inner)(scope, receive, send)
        finally:
            body_limit.ceiling = original

    asyncio.run(main())
    return seen, sent


def test_an_upload_still_streams_piece_by_piece():
    seen, sent = _run([b"a" * 30, b"b" * 30, b"c" * 30])
    assert [len(m["body"]) for m in seen] == [30, 30, 30]
    assert sent[0]["status"] == 400  # the inner answer, untouched


def test_a_length_that_lies_is_counted_all_the_same():
    seen, sent = _run([b"a" * 60, b"b" * 60, b"c" * 60], declared=10)
    assert len(seen) == 1  # the piece past the ceiling never reached the application
    assert sent[0]["status"] == 413
    assert b"parser said no" not in b"".join(m.get("body", b"") for m in sent)


def test_a_declared_length_is_refused_before_one_byte_is_read():
    seen, sent = _run([b"a" * 500], declared=500)
    assert seen == [] and sent[0]["status"] == 413


# --- The real numbers --------------------------------------------------------------
def test_the_ceilings_are_the_features_own_limits(db):
    from lembas.api.audio import MAX_AUDIO_BYTES
    from lembas.services import device_files, export_format, settings_store
    from lembas.services import files as files_service

    slack = body_limit.SLACK
    assert body_limit.ceiling("/auth/login") == body_limit.SMALLEST
    assert body_limit.ceiling("/api/files") == files_service.limits().max_upload_bytes + slack
    assert body_limit.ceiling("/api/audio/transcribe") == MAX_AUDIO_BYTES + slack
    assert body_limit.ceiling("/admin/import/file") == (
        export_format.MAX_FILE[export_format.KIND_ADMIN] + slack
    )
    assert body_limit.ceiling("/files/device/t/upload") == device_files.WRITE_MAX_BYTES + slack
    body_limit._tree = None
    tree_mb = settings_store.extraction(db)["tree_upload_mb"]
    assert body_limit.ceiling("/files/upload") == tree_mb * body_limit.MB + slack
    assert body_limit.ceiling("/admin/backups/restore") == body_limit.BACKUP_BYTES
    # A python answer carries the frame's files, base64.
    from lembas.api.pyodide import frame_limits

    assert body_limit.ceiling("/chat/c/page/answer") > frame_limits()["files_bytes"] * 4 // 3
    # Nothing is smaller than the sign-in doors, nothing larger than LARGEST.
    rules = {rule for _, rule in CLASSES}
    values = [getattr(body_limit, rule)() for rule in rules]
    assert min(values) == body_limit.SMALLEST
    assert max(values) <= body_limit.LARGEST


def test_the_tree_setting_cannot_outgrow_the_largest_ceiling():
    """`settings_store.extraction` clamps `tree_upload_mb`; LARGEST is above
    the clamp."""
    import inspect

    from lembas.services import settings_store

    source = inspect.getsource(settings_store.extraction)
    clamp = re.search(r'"tree_upload_mb"\] = min\(.*, ([\d_]+)\)$', source, re.M)
    assert clamp and int(clamp.group(1)) == body_limit.TREE_UPLOAD_MAX_MB


def test_nginx_takes_exactly_the_largest_ceiling():
    conf = (Path(__file__).resolve().parents[1] / "deploy" / "nginx-vhost.conf").read_text()
    size = re.search(r"^\s*client_max_body_size (\d+)m;", conf, re.M)
    assert size, "client_max_body_size must be a number of megabytes"
    assert int(size.group(1)) * body_limit.MB == body_limit.LARGEST
