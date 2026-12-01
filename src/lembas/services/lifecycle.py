"""The instance going down: one flag everything long-lived looks at.

A stop used to wait on whatever was still open. The server asks every
connection to finish and runs the application's own shutdown only once they
have -- and a stream of server-sent events never finishes by itself, so the
replies were never told to stop, the streams following them never ended, and
the service manager killed the process when its patience ran out.

So the order is turned round. The stop signal sets this flag at once
(`main.py` hooks it), and:

- every stream of events ends: `guard()` wraps the body of each one, and a
  client that was following opens it again, which is what it does when a
  connection drops;
- the background work is stopped and the replies being written are kept and
  marked interrupted, exactly as they were before (`main.py:stop_background`)
  -- only now while their followers are still there to be sent the last frame;
- linked devices and terminals are told the instance is going away;
- and a watchdog ends the process if all of that has not let it go within
  `HARD_SECONDS`: a thread stuck in a call that cannot be cancelled must not
  be what decides how long a restart takes.

The flag is a `threading.Event` because it is set from a signal handler and
read from worker threads; each waiting coroutine has an `asyncio.Event` of its
own loop, woken through `call_soon_threadsafe`.
"""

from __future__ import annotations

import asyncio
import contextlib
import contextvars
import logging
import os
import threading
from collections.abc import AsyncIterator
from typing import TypeVar

log = logging.getLogger(__name__)

# How long a request already being answered is given to finish before the
# server cancels it (`cli.py` hands this to the server).
GRACEFUL_SECONDS = 8.0
# How long a stream that ends by itself once the replies are stopped -- one
# following a reply -- is given to send its last frame before it is closed.
DRAIN_SECONDS = 4.0
# How long one stage of `main.py:stop_background` may take.
STAGE_SECONDS = 5.0
# The whole stop, from the signal: past this the process ends itself.
HARD_SECONDS = 25.0

_flag = threading.Event()
_lock = threading.Lock()
_waiters: set[tuple[asyncio.AbstractEventLoop, asyncio.Event]] = set()
_watchdog: threading.Thread | None = None

T = TypeVar("T")


def stopping() -> bool:
    """Whether the instance has been told to stop."""
    return _flag.is_set()


def begin(*, deadline: float | None = None) -> bool:
    """Say the instance is stopping. Safe from a signal handler and from any
    thread, and idempotent: True the first time only.

    `deadline`: seconds after which the process is ended, whatever is still
    open. Only the real stop signal passes one."""
    with _lock:
        if _flag.is_set():
            return False
        _flag.set()
        waiters = list(_waiters)
    for loop, event in waiters:
        with contextlib.suppress(RuntimeError):  # that loop has closed
            loop.call_soon_threadsafe(event.set)
    if deadline is not None:
        _arm(deadline)
    return True


def reset() -> None:
    """For tests: the instance is running again."""
    with _lock:
        _flag.clear()
        _waiters.clear()


async def wait() -> None:
    """Return once the instance is stopping."""
    if _flag.is_set():
        return
    entry = (asyncio.get_running_loop(), asyncio.Event())
    with _lock:
        _waiters.add(entry)
        already = _flag.is_set()
    try:
        if not already:
            await entry[1].wait()
    finally:
        with _lock:
            _waiters.discard(entry)


async def sleep(seconds: float) -> bool:
    """`asyncio.sleep` that a stop cuts short. True when the instance is
    stopping -- the loop that called should end rather than go round again."""
    if _flag.is_set():
        return True
    try:
        await asyncio.wait_for(wait(), max(0.0, seconds))
    except TimeoutError:
        return False
    return True


async def guard(
    stream: AsyncIterator[T], *, grace: float = 0.0, farewell: T | None = None
) -> AsyncIterator[T]:
    """`stream`, ended when the instance stops.

    Every long-lived response body goes through this. While the instance runs
    it changes nothing. Once it is stopping, the stream gets `grace` more
    seconds to end by itself (a reply's follower sends its last frame as soon
    as the reply is stopped and written), and is then closed -- its `finally`
    blocks run, as they do when the client goes away -- and `farewell`, when
    given, is the last thing sent.

    Each step runs in a task of its own so that it can be raced against the
    flag, and all of them in **one** context: a generator that sets a
    `ContextVar` (the language) on its first step still finds it on its last.
    """
    iterator = stream.__aiter__()
    loop = asyncio.get_running_loop()
    context = contextvars.copy_context()
    stop: asyncio.Future = loop.create_task(wait())
    step: asyncio.Future | None = None
    # When the stream is closed whatever it is doing: set once the flag is seen.
    until: float | None = None
    cut = False
    try:
        while True:
            step = loop.create_task(iterator.__anext__(), context=context)
            if until is None:
                await asyncio.wait({step, stop}, return_when=asyncio.FIRST_COMPLETED)
                if stop.done():
                    until = loop.time() + max(0.0, grace)
            if not step.done():
                left = until - loop.time() if until is not None else 0.0
                if left > 0:
                    await asyncio.wait({step}, timeout=left)
                if not step.done():
                    cut = True
                    break
            finished, step = step, None
            try:
                item = finished.result()
            except StopAsyncIteration:
                return
            yield item
            if until is not None and loop.time() >= until:
                cut = True
                break
    finally:
        stop.cancel()
        if step is not None:
            step.cancel()
            await _settled(step)
        await _settled(loop.create_task(_close(iterator), context=context))
    if cut and farewell is not None:
        yield farewell


async def _settled(task: asyncio.Future) -> None:
    """Wait for `task` and take its outcome, whatever it was: a cancellation
    of the *caller* still passes through, which `suppress` would have eaten."""
    await asyncio.wait({task})
    if not task.cancelled():
        task.exception()


async def _close(iterator) -> None:
    close = getattr(iterator, "aclose", None)
    if close is not None:
        await close()


def _arm(deadline: float) -> None:
    global _watchdog
    if _watchdog is not None:
        return

    def run() -> None:
        # Not `_flag.wait`: it is set already. A plain timed wait on an event
        # nothing sets -- the thread is a daemon and dies with a clean exit.
        threading.Event().wait(deadline)
        me = threading.current_thread()
        names = sorted({t.name for t in threading.enumerate() if t is not me})
        log.error(
            "the instance did not stop within %.0f s and is ending itself; still running: %s",
            deadline,
            ", ".join(names) or "nothing",
        )
        logging.shutdown()
        # Nothing is lost that a kill would not lose: every write is its own
        # transaction, and a reply that was being written is marked
        # interrupted by `stop_background` long before this.
        os._exit(0)

    _watchdog = threading.Thread(target=run, name="lembas-stop-watchdog", daemon=True)
    _watchdog.start()


__all__ = [
    "DRAIN_SECONDS",
    "GRACEFUL_SECONDS",
    "HARD_SECONDS",
    "STAGE_SECONDS",
    "begin",
    "guard",
    "reset",
    "sleep",
    "stopping",
    "wait",
]
