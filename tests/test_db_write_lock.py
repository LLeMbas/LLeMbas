"""A transaction that writes takes its write lock when it begins.

Two files are attached to every connection (the main database and the blob
store). With the driver's default, deferred, transaction a write to the blob
store locked only that file; a read of the main file then pinned a snapshot of
it; and a write to the main file afterwards failed with "database is locked"
the moment any other connection had committed in between -- immediately, not
after `busy_timeout`. Deleting a chat that holds a file a device showed does
those three things in that order, and the search indexer and a chat being
named are the other writers: a delete that failed now and then.
"""

from __future__ import annotations

import threading
import time

from sqlalchemy import text

from lembas.db.session import get_engine


def _tables(engine) -> None:
    with engine.begin() as connection:
        connection.execute(text("CREATE TABLE lock_probe (x)"))
        connection.execute(text("CREATE TABLE blobs.lock_probe (x)"))


def test_blob_store_first_then_the_main_file_is_not_refused():
    engine = get_engine()
    _tables(engine)
    wrote_at: dict[str, float] = {}

    def other_writer() -> None:
        with engine.begin() as connection:
            connection.execute(text("INSERT INTO lock_probe VALUES ('other')"))
        wrote_at["other"] = time.monotonic()

    with engine.connect() as first:
        first.execute(text("INSERT INTO blobs.lock_probe VALUES ('blob')"))
        first.execute(text("SELECT count(*) FROM lock_probe")).all()
        thread = threading.Thread(target=other_writer, daemon=True)
        thread.start()
        # The other writer waits: the main file is already this transaction's.
        thread.join(0.5)
        assert thread.is_alive(), "a second writer got in between"
        # ... so this is not a write on a snapshot somebody else has moved past.
        first.execute(text("INSERT INTO lock_probe VALUES ('first')"))
        first.commit()
        committed = time.monotonic()
    thread.join(10)
    assert not thread.is_alive()
    assert wrote_at["other"] >= committed
    with engine.connect() as reader:
        rows = reader.execute(text("SELECT x FROM lock_probe ORDER BY rowid")).scalars().all()
    assert rows == ["first", "other"]


def test_a_reader_is_not_held_up_by_an_open_write():
    engine = get_engine()
    _tables(engine)
    with engine.connect() as writer:
        writer.execute(text("INSERT INTO lock_probe VALUES ('pending')"))
        began = time.monotonic()
        with engine.connect() as reader:
            seen = reader.execute(text("SELECT count(*) FROM lock_probe")).scalar()
            # A read begins no transaction, so it took no lock either.
            assert not reader.connection.dbapi_connection.in_transaction
        assert seen == 0 and time.monotonic() - began < 1.0
        writer.rollback()


def test_a_read_only_session_begins_nothing():
    from lembas.db.session import session_scope

    with session_scope() as db:
        db.execute(text("SELECT 1")).all()
        assert not db.connection().connection.dbapi_connection.in_transaction
