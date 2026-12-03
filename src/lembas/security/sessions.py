"""Login session lifecycle.

The browser holds an opaque random token in an httpOnly cookie. The database
stores only its SHA-256, so a dump of the sessions table cannot be replayed as
a live login. Tokens are compared by hash lookup, and revoking is a DELETE.
"""

from __future__ import annotations

import hashlib
import secrets
from datetime import UTC, datetime, timedelta

from sqlalchemy import select
from sqlalchemy.orm import Session as DBSession

from lembas.config import settings
from lembas.db.models import Session as SessionRow
from lembas.db.models import User

COOKIE_NAME = "lembas_session"
TOKEN_BYTES = 32


def _hash_token(token: str) -> str:
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


def create_session(
    db: DBSession,
    user: User,
    *,
    user_agent: str = "",
    ip_address: str = "",
) -> str:
    """Open a session for a user and return the raw token for the cookie.

    The raw token is returned exactly once and never persisted.
    """
    token = secrets.token_urlsafe(TOKEN_BYTES)
    row = SessionRow(
        user_id=user.id,
        token_hash=_hash_token(token),
        expires_at=datetime.now(UTC) + timedelta(seconds=settings.session_ttl),
        user_agent=user_agent[:500],
        ip_address=ip_address[:45],
    )
    db.add(row)
    user.last_login_at = datetime.now(UTC)
    db.commit()
    return token


def resolve_session(db: DBSession, token: str | None) -> User | None:
    """Return the signed-in user for a cookie value, or None.

    Expired and orphaned sessions are cleaned up as they are encountered, which
    keeps the table tidy without needing a scheduled job.
    """
    if not token:
        return None

    row = db.scalar(select(SessionRow).where(SessionRow.token_hash == _hash_token(token)))
    if row is None:
        return None

    # SQLite hands back naive datetimes even for timezone-aware columns.
    expires_at = row.expires_at
    if expires_at.tzinfo is None:
        expires_at = expires_at.replace(tzinfo=UTC)

    if expires_at < datetime.now(UTC):
        db.delete(row)
        db.commit()
        return None

    user = db.get(User, row.user_id)
    if user is None or not user.active:
        db.delete(row)
        db.commit()
        return None

    return user


def revoke_session(db: DBSession, token: str | None) -> None:
    if not token:
        return
    row = db.scalar(select(SessionRow).where(SessionRow.token_hash == _hash_token(token)))
    if row is not None:
        db.delete(row)
        db.commit()


def revoke_all_for_user(db: DBSession, user: User) -> None:
    """End every browser session of a user. Used when deactivating or changing
    a password. Apps and linked computers hold API tokens, which this leaves
    alone: `sign_out_everywhere` ends those too."""
    for row in db.scalars(select(SessionRow).where(SessionRow.user_id == user.id)):
        db.delete(row)
    db.commit()


async def cut_off(user_id: str) -> None:
    """End an account's live device links and shells at once. Revoking is not
    enough: a linked LLeMbas CLI and an open terminal are sockets of their
    own, and they would otherwise run until they idled out."""
    import contextlib

    from lembas.services import device_link
    from lembas.services.agent import terminal as terminal_service

    for link in device_link.linked_for(user_id):
        device_link.unregister(link)
        with contextlib.suppress(Exception):
            await link.close(device_link.CLOSE_REFUSED, "account closed")
    await terminal_service.close_for_owner(user_id)


async def sign_out_everywhere(db: DBSession, user: User) -> int:
    """Every browser session, every API token -- the apps', and each linked
    computer's -- and the sockets they hold open. What an administrator's
    password reset does, and a person's own change when they ask. Returns
    how many tokens were revoked."""
    from lembas.db.models import ApiToken
    from lembas.security import api_tokens

    revoke_all_for_user(db, user)
    tokens = list(db.scalars(select(ApiToken).where(ApiToken.user_id == user.id)))
    for token in tokens:
        api_tokens.revoke(db, token)
    await cut_off(user.id)
    return len(tokens)
