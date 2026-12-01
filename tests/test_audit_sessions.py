"""The audit log and the session its caller already holds.

`audit.record` wrote in a session of its own while the route calling it still
held the request's: two of the pool's connections in one thread. Enough
requests doing that at once each wait for a second connection the others
hold. A caller now passes its session, and what is audited -- and when it
becomes durable -- stays what it was.
"""

from __future__ import annotations

import time
from contextlib import contextmanager

from sqlalchemy import event, func, select, text

from lembas.db.models import AuditEvent, Setting
from lembas.db.session import get_engine, get_session_factory, release, session_scope
from lembas.services import audit


@contextmanager
def _peak():
    """The most pooled connections out at once while the block runs."""
    pool = get_engine().pool
    seen = {"peak": pool.checkedout()}

    def note(*_):
        # `checkedout()` already counts the connection being handed over.
        seen["peak"] = max(seen["peak"], pool.checkedout())

    event.listen(pool, "checkout", note)
    try:
        yield seen
    finally:
        event.remove(pool, "checkout", note)


def _events(action: str) -> int:
    with session_scope() as db:
        return int(
            db.scalar(select(func.count()).select_from(AuditEvent).where(
                AuditEvent.action == action
            )) or 0
        )


def test_a_caller_that_has_only_read_gives_its_connection_back_first():
    db = get_session_factory()()
    try:
        db.execute(text("SELECT 1")).all()  # the request's session now holds one
        assert get_engine().pool.checkedout() == 1
        with _peak() as seen:
            audit.record("auth.login_failed", summary="a wrong password", db=db)
        assert seen["peak"] == 1
        # On record whatever the caller does next: a refusal rolls back.
        db.rollback()
        assert _events("auth.login_failed") == 1
    finally:
        db.close()


def test_without_the_session_it_still_took_two():
    """What the argument is for: the same call, the old way."""
    db = get_session_factory()()
    try:
        db.execute(text("SELECT 1")).all()
        with _peak() as seen:
            audit.record("auth.login_failed", summary="a wrong password")
        assert seen["peak"] == 2
    finally:
        db.close()


def test_a_caller_in_the_middle_of_a_write_takes_the_event_with_it():
    """A write sent and not committed holds the database's write lock: a
    second connection waited five seconds for it and gave up, and the event
    was lost. It joins the caller's transaction instead, at once."""
    db = get_session_factory()()
    try:
        db.add(Setting(key="probe", value={}))
        db.flush()
        began = time.monotonic()
        with _peak() as seen:
            audit.record("token.create", summary="made a token", db=db)
        assert time.monotonic() - began < 2.0
        assert seen["peak"] == 1
        # Not durable before the change it describes is ...
        assert _events("token.create") == 0
        db.commit()
        assert _events("token.create") == 1
    finally:
        db.close()


def test_and_is_undone_with_it():
    db = get_session_factory()()
    try:
        db.add(Setting(key="probe", value={}))
        db.flush()
        audit.record("token.create", summary="made a token", db=db)
        db.rollback()
    finally:
        db.close()
    assert _events("token.create") == 0


def test_pending_changes_of_the_caller_are_left_alone():
    """Changes not yet sent are not ours to commit or to drop: the event is
    written on its own, as it always was, and the caller's work stays pending."""
    db = get_session_factory()()
    try:
        row = Setting(key="probe", value={})
        db.add(row)
        audit.record("auth.login", summary="signed in", db=db)
        assert _events("auth.login") == 1
        assert row in db.new
        with session_scope() as other:
            assert other.get(Setting, "probe") is None
        db.rollback()
        assert _events("auth.login") == 1
    finally:
        db.close()


def test_release_keeps_what_was_loaded_and_refuses_work_in_progress():
    db = get_session_factory()()
    try:
        db.add(Setting(key="kept", value={"a": 1}))
        db.commit()
        loaded = db.get(Setting, "kept")
        assert get_engine().pool.checkedout() == 1
        assert release(db) is True
        assert get_engine().pool.checkedout() == 0
        assert loaded.value == {"a": 1}  # no reload, no new transaction
        assert get_engine().pool.checkedout() == 0

        loaded.value = {"a": 2}
        assert release(db) is False  # a pending change
        db.flush()
        assert release(db) is False  # a write in progress
        db.rollback()
    finally:
        db.close()


def test_a_failed_sign_in_is_recorded_on_one_connection(client, registered):
    client.post("/auth/logout")
    with _peak() as seen:
        response = client.post(
            "/auth/login",
            data={"email": registered["email"], "password": "not-the-password"},
            follow_redirects=False,
        )
    assert response.status_code < 500
    assert _events("auth.login_failed") == 1
    assert seen["peak"] == 1


def test_a_relayed_call_does_not_hold_a_connection_while_it_waits(
    client, db, registered, monkeypatch
):
    """`/api/v1/search`: the request's session had read the settings and then
    kept its connection for as long as the provider took. Five searches and a
    few completions at once were most of the pool, held by requests doing
    nothing with it."""
    from lembas.services import search as search_service
    from tests.test_api_services import _bearer, _search

    _search(db)
    headers = _bearer(db)
    db.commit()
    db.close()
    held: list[int] = []

    async def run(config, query, limit=None):
        held.append(get_engine().pool.checkedout())
        return []

    monkeypatch.setattr(search_service, "run", run)
    response = client.post(
        "/api/v1/search", json={"query": "the road goes ever on"}, headers=headers
    )
    assert response.status_code == 200, response.text
    assert held == [0]
