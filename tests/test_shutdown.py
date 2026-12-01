"""Stopping the instance ends what is open, at once (services/lifecycle.py).

The server waits for every open connection before it runs the application's
shutdown, and a stream of events never ends by itself -- so a stop with one
app or one tab connected hung until the service manager killed the process.
Now the stop signal ends the streams, stops the replies while their followers
can still be told, and says goodbye to the linked devices.
"""

from __future__ import annotations

import asyncio
import contextvars
import json
import os
import signal
import socket
import subprocess
import sys
import threading
import time

import httpx
import pytest
from fastapi import FastAPI
from sqlalchemy import select

from lembas.db.models import Chat, Message, User
from lembas.services import chat as chat_service
from lembas.services import generation as generation_service
from lembas.services import lifecycle

# What "at once" means here: generous for a loaded machine, and far below the
# minute and a half a service manager waits.
PROMPT = 5.0


async def _forever(closed: list[str]):
    try:
        while True:
            yield "frame"
            await asyncio.sleep(0.05)
    finally:
        closed.append("closed")


async def _collect(stream) -> list:
    return [item async for item in stream]


def test_a_stream_that_never_ends_ends_when_the_instance_stops():
    closed: list[str] = []

    async def scenario():
        reading = asyncio.create_task(_collect(lifecycle.guard(_forever(closed))))
        await asyncio.sleep(0.2)
        assert not reading.done()
        began = time.monotonic()
        lifecycle.begin()
        frames = await asyncio.wait_for(reading, PROMPT)
        return frames, time.monotonic() - began

    frames, took = asyncio.run(scenario())
    assert frames and set(frames) == {"frame"}
    assert took < 1.0
    # Its own cleanup ran, as it does when a client goes away.
    assert closed == ["closed"]


def test_a_stream_blocked_on_something_else_is_still_ended():
    """A relay waiting on a provider that says nothing: no frame, no sleep to
    come back from -- the step itself is abandoned."""
    closed: list[str] = []

    async def silent():
        try:
            await asyncio.Event().wait()
            yield b"never"
        finally:
            closed.append("closed")

    async def scenario():
        reading = asyncio.create_task(
            _collect(lifecycle.guard(silent(), farewell=b"bye"))
        )
        await asyncio.sleep(0.1)
        lifecycle.begin()
        return await asyncio.wait_for(reading, PROMPT)

    assert asyncio.run(scenario()) == [b"bye"]
    assert closed == ["closed"]


def test_a_stream_given_grace_sends_its_own_last_frame():
    """A reply's follower ends by itself once the reply is stopped: it is let
    finish, and nothing is added after its own ending."""

    async def follower(done: asyncio.Event):
        while not done.is_set():
            yield "tail"
            await asyncio.sleep(0.02)
        yield "done"

    async def scenario():
        done = asyncio.Event()
        reading = asyncio.create_task(
            _collect(lifecycle.guard(follower(done), grace=PROMPT, farewell="cut"))
        )
        await asyncio.sleep(0.1)
        lifecycle.begin()
        await asyncio.sleep(0.1)
        done.set()
        return await asyncio.wait_for(reading, PROMPT)

    frames = asyncio.run(scenario())
    assert frames[-1] == "done" and "cut" not in frames


def test_grace_runs_out():
    async def scenario():
        closed: list[str] = []
        began = time.monotonic()
        lifecycle.begin()
        frames = await asyncio.wait_for(
            _collect(lifecycle.guard(_forever(closed), grace=0.3, farewell="cut")), PROMPT
        )
        return frames, time.monotonic() - began, closed

    frames, took, closed = asyncio.run(scenario())
    assert frames[-1] == "cut" and 0.25 < took < 2.0 and closed == ["closed"]


def test_a_guarded_stream_keeps_its_context_between_steps():
    """Each step runs in a task of its own; what one sets the next still reads."""
    language: contextvars.ContextVar[str] = contextvars.ContextVar("language", default="en")

    async def stream():
        language.set("sk")
        yield language.get()
        yield language.get()

    assert asyncio.run(_collect(lifecycle.guard(stream()))) == ["sk", "sk"]


def test_a_guarded_stream_that_ends_or_fails_does_so_unchanged():
    async def short():
        yield 1
        yield 2

    async def broken():
        yield 1
        raise ValueError("upstream")

    assert asyncio.run(_collect(lifecycle.guard(short()))) == [1, 2]
    with pytest.raises(ValueError):
        asyncio.run(_collect(lifecycle.guard(broken())))


def test_sleep_is_cut_short():
    async def scenario():
        assert await lifecycle.sleep(0.01) is False
        waiting = asyncio.create_task(lifecycle.sleep(60))
        await asyncio.sleep(0.05)
        lifecycle.begin()
        return await asyncio.wait_for(waiting, PROMPT)

    assert asyncio.run(scenario()) is True


def test_begin_wakes_a_loop_in_another_thread():
    """The signal handler's side: `begin` is called from outside the loop."""
    woke = threading.Event()

    def other():
        async def waiter():
            await lifecycle.wait()
            woke.set()

        asyncio.run(waiter())

    thread = threading.Thread(target=other, daemon=True)
    thread.start()
    time.sleep(0.2)
    assert lifecycle.begin() is True
    assert lifecycle.begin() is False  # once
    assert woke.wait(PROMPT)
    thread.join(PROMPT)


# --- Through the application --------------------------------------------------


def _after(seconds: float, work) -> threading.Timer:
    timer = threading.Timer(seconds, work)
    timer.daemon = True
    timer.start()
    return timer


def _app_token(db, scopes=("app",)) -> str:
    from lembas.security import api_tokens

    user = db.scalars(select(User).order_by(User.created_at)).first()
    _, raw = api_tokens.create(db, user, name="phone", scopes=list(scopes))
    db.commit()
    return raw


def test_the_events_stream_ends_when_the_instance_stops(client, db, registered):
    """`GET /api/v2/events` stays open for as long as an app runs. The test
    client reads a response whole, so this returns only because the stream
    ended -- and it has to, promptly."""
    raw = _app_token(db)
    timer = _after(0.5, lifecycle.begin)
    began = time.monotonic()
    try:
        response = client.get("/api/v2/events", headers={"Authorization": f"Bearer {raw}"})
    finally:
        timer.cancel()
    took = time.monotonic() - began
    assert response.status_code == 200
    assert took < PROMPT, took
    # A plain end: nothing an app would show as an error, and no `close` --
    # the app's reconnect is what follows.
    assert "event: error" not in response.text and "event: close" not in response.text


def test_the_activity_stream_ends_when_the_instance_stops(client, db, registered, make_chat):
    raw = _app_token(db)
    chat_id = make_chat()
    timer = _after(0.5, lifecycle.begin)
    began = time.monotonic()
    try:
        response = client.get(
            f"/api/v2/chats/{chat_id}/activity/events",
            headers={"Authorization": f"Bearer {raw}"},
        )
    finally:
        timer.cancel()
    assert response.status_code == 200
    assert time.monotonic() - began < PROMPT


@pytest.fixture
def held(monkeypatch):
    """A reply that is written for as long as nobody stops it, and that takes
    a stop the way the real one does: stopped, interrupted, then done."""

    async def run(generation):
        try:
            await asyncio.Event().wait()
        except asyncio.CancelledError:
            generation.stopped = True
            generation.interrupted = True
            raise
        finally:
            generation.done = True

    monkeypatch.setattr(generation_service, "_run", run)


def _unfinished_reply(db, chat_id: str) -> str:
    chat = db.get(Chat, chat_id)
    chat_service.create_message(db, chat, "user", "What news from the Mark?")
    reply = chat_service.create_message(db, chat, "assistant", "", complete_=False)
    db.commit()
    return reply.id


def _stop_as_the_signal_does(client) -> None:
    """What the signal handler starts on the loop (`main._hook_stop_signals`)."""
    from lembas import main

    async def stop():
        lifecycle.begin()
        await main.stop_background()

    client.portal.call(stop)


def test_a_reply_being_followed_is_stopped_and_its_follower_told(
    client, db, registered, make_chat, held
):
    """The order that used to deadlock: the page follows a reply; the reply is
    only stopped by the application's shutdown; the shutdown waited for the
    page's stream. Now the stop reaches the reply first, and the stream ends
    with its usual last frames -- `done`, then `close` -- not cut."""
    chat_id = make_chat()
    reply_id = _unfinished_reply(db, chat_id)
    timer = _after(0.5, lambda: _stop_as_the_signal_does(client))
    began = time.monotonic()
    try:
        response = client.get(f"/api/chats/{chat_id}/messages/{reply_id}/stream")
    finally:
        timer.cancel()
    assert response.status_code == 200
    assert time.monotonic() - began < PROMPT
    names = [line[7:] for line in response.text.splitlines() if line.startswith("event: ")]
    assert names[-2:] == ["done", "close"], names[-5:]
    generation = generation_service.get(reply_id)
    assert generation.interrupted and generation.done


def test_the_app_s_reply_stream_ends_the_same_way(client, db, registered, make_chat, held):
    raw = _app_token(db)
    chat_id = make_chat()
    reply_id = _unfinished_reply(db, chat_id)
    timer = _after(0.5, lambda: _stop_as_the_signal_does(client))
    began = time.monotonic()
    try:
        response = client.get(
            f"/api/v2/chats/{chat_id}/messages/{reply_id}/stream",
            headers={"Authorization": f"Bearer {raw}"},
        )
    finally:
        timer.cancel()
    assert response.status_code == 200
    assert time.monotonic() - began < PROMPT
    assert db.get(Message, reply_id) is not None


def test_stopping_twice_is_one_stop(client, registered):
    from lembas import main

    async def twice():
        return main.stop_background() is main.stop_background()

    assert client.portal.call(twice) is True


def test_a_streamed_completion_is_said_to_be_cut_not_left_looking_finished():
    """`/v1/chat/completions`, streaming: a body that merely ended reads as a
    whole reply to a client that does not wait for `[DONE]`. The last frame is
    an error a client retries on, and the relay's cleanup still runs."""
    from fastapi.testclient import TestClient

    from lembas.api.v1 import openai as v1

    cleaned: list[str] = []

    async def cleanup() -> None:
        cleaned.append("cleaned")

    async def upstream():
        yield b'data: {"choices":[{"delta":{"content":"The road goes"}}]}\n\n'
        await asyncio.Event().wait()

    app = FastAPI()

    @app.get("/relay")
    async def relay():
        return v1._Relay(upstream(), cleanup)

    timer = _after(0.5, lifecycle.begin)
    try:
        with TestClient(app) as test_client:
            began = time.monotonic()
            body = test_client.get("/relay").text
    finally:
        timer.cancel()
    assert time.monotonic() - began < PROMPT
    frames = [line[6:] for line in body.splitlines() if line.startswith("data: ")]
    assert "[DONE]" not in frames
    last = json.loads(frames[-1])
    assert last["error"]["code"] == 503 and last["error"]["type"] == "server_error"
    assert cleaned == ["cleaned"]


def test_linked_devices_are_told_the_instance_is_going_away():
    from lembas.services import device_link

    said: list[tuple[int, str]] = []

    async def close(code, reason):
        said.append((code, reason))

    async def send_text(text):
        return None

    link = device_link.Link(
        token_id="t1", user_id="u1", name="laptop", send_text=send_text, close=close
    )

    async def scenario():
        await device_link.register(link)
        try:
            await device_link.shutdown()
        finally:
            device_link.unregister(link)

    asyncio.run(scenario())
    # Going away -- and never a code a device reads as "stop dialling".
    assert [code for code, _ in said] == [1001]
    assert device_link.CLOSE_GOING_AWAY not in (
        1008, device_link.CLOSE_REFUSED, device_link.CLOSE_PROTOCOL
    )


def test_every_event_stream_is_guarded():
    """A stream added later and not guarded is the hang again, silently: every
    `text/event-stream` response in the application names `lifecycle.guard`."""
    import pathlib
    import re

    import lembas

    root = pathlib.Path(lembas.__file__).parent / "api"
    missing = []
    for path in sorted(root.rglob("*.py")):
        source = path.read_text(encoding="utf-8")
        for match in re.finditer(r'media_type="text/event-stream"', source):
            call = source[max(0, match.start() - 700) : match.start()]
            if "lifecycle.guard(" not in call:
                missing.append(f"{path.name}:{source[: match.start()].count(chr(10)) + 1}")
    assert not missing, missing


# --- The real process ---------------------------------------------------------


def _free_port() -> int:
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        return probe.getsockname()[1]


@pytest.mark.slow
def test_the_real_server_stops_promptly_with_streams_and_a_device_open(
    client, db, registered, tmp_path
):
    """`lembas-server serve` with an app's event stream and a device's link
    open, sent SIGTERM: the stream ends, the device is told, and the process
    is gone in seconds. Before, it sat in "Waiting for connections to close"
    until it was killed."""
    from websockets.sync.client import connect as ws_connect

    from lembas.config import settings

    raw = _app_token(db, scopes=("app", "link"))
    port = _free_port()
    env = {
        "PATH": "/usr/bin:/bin",
        "HOME": str(tmp_path),
        "LEMBAS_DATA_DIR": str(settings.data_dir),
        "LEMBAS_HOST": "127.0.0.1",
        "LEMBAS_PORT": str(port),
        "LEMBAS_SECRET_KEY": os.environ["LEMBAS_SECRET_KEY"],
        "LEMBAS_LOG_LEVEL": "info",
        "PYTHONPATH": os.environ.get("PYTHONPATH", ""),
    }
    log_path = tmp_path / "server.log"
    process = None
    with open(log_path, "w") as log_file:
        try:
            process = subprocess.Popen(
                [sys.executable, "-m", "lembas.cli", "serve"],
                env=env,
                stdout=log_file,
                stderr=subprocess.STDOUT,
            )
            base = f"http://127.0.0.1:{port}"
            deadline = time.monotonic() + 60
            while True:
                assert process.poll() is None, log_path.read_text()
                try:
                    httpx.get(f"{base}/healthz", timeout=1.0)
                    break
                except httpx.TransportError:
                    assert time.monotonic() < deadline, "the server never answered"
                    time.sleep(0.2)

            auth = {"Authorization": f"Bearer {raw}"}
            ended: dict[str, object] = {}

            def follow() -> None:
                try:
                    with httpx.stream(
                        "GET", f"{base}/api/v2/events", headers=auth, timeout=30.0
                    ) as response:
                        ended["status"] = response.status_code
                        for chunk in response.iter_text():
                            ended.setdefault("first", chunk)
                    ended["how"] = "ended"
                except Exception as exc:  # what an app would call an error
                    ended["how"] = repr(exc)

            reader = threading.Thread(target=follow, daemon=True)
            reader.start()
            with ws_connect(
                f"ws://127.0.0.1:{port}/api/devices/link", additional_headers=auth
            ) as device:
                deadline = time.monotonic() + 15
                while "first" not in ended:
                    assert time.monotonic() < deadline, "the stream never opened"
                    time.sleep(0.05)

                began = time.monotonic()
                process.send_signal(signal.SIGTERM)
                code = process.wait(timeout=20)
                took = time.monotonic() - began
                reader.join(5)
                closed_with = None
                try:
                    device.recv(timeout=5)
                except Exception as exc:
                    received = getattr(exc, "rcvd", None)
                    closed_with = getattr(received, "code", None)

            output = log_path.read_text()
            assert took < 6, (took, output)
            # Ended by the signal it was sent, as a clean stop reads.
            assert code in (0, -signal.SIGTERM), (code, output)
            assert ended.get("status") == 200
            # The body ended; it was not torn off mid-chunk.
            assert ended.get("how") == "ended", ended
            assert closed_with == 1001, closed_with
            assert "LLeMbas stopped" in output
            assert "ending itself" not in output
        finally:
            if process is not None and process.poll() is None:
                process.kill()
                process.wait(timeout=10)
