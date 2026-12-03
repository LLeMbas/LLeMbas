"""What a password change signs out.

An administrator's reset signs the account out everywhere: browser sessions,
API tokens (apps, and each linked computer's), and the sockets those hold.
A person's own change signs out their other browsers and keeps apps and
linked computers -- unless they tick the one box that asks for everything.
"""

from __future__ import annotations

import pytest
from sqlalchemy import func, select

from lembas.db.models import ApiToken, User
from lembas.db.models import Session as SessionRow
from lembas.security import api_tokens, sessions
from tests.conftest import join

NEW = "a-much-better-password"


@pytest.fixture
def cut(monkeypatch):
    """Who had their live links and shells cut off."""
    seen: list[str] = []

    async def cut_off(user_id: str) -> None:
        seen.append(user_id)

    monkeypatch.setattr(sessions, "cut_off", cut_off)
    return seen


def _count(db, model, user_id) -> int:
    db.expire_all()
    return db.scalar(select(func.count()).select_from(model).where(model.user_id == user_id))


def _token(db, user, name="app", host=""):
    token, _raw = api_tokens.create(db, user, name=name, scopes=["api"], device_host=host)
    return token


def _change(client, registered, **extra):
    return client.post(
        "/api/preferences/password",
        data={"current_password": registered["password"], "new_password": NEW,
              "confirm_password": NEW, **extra},
        follow_redirects=False,
    )


def test_an_own_change_keeps_apps_and_linked_computers(client, db, registered, cut):
    me = db.scalars(select(User)).first()
    sessions.create_session(db, me)  # another browser
    _token(db, me)
    _token(db, me, "laptop", host="laptop")
    assert _count(db, SessionRow, me.id) == 2

    response = _change(client, registered)
    assert "apps+and+linked+computers+stay+signed+in" in response.headers["location"].replace(
        "%20", "+")
    assert _count(db, SessionRow, me.id) == 1  # this browser's new one
    assert _count(db, ApiToken, me.id) == 2
    assert cut == []
    assert client.get("/settings").status_code == 200  # still signed in here


def test_an_own_change_with_the_box_signs_out_everything(client, db, registered, cut):
    me = db.scalars(select(User)).first()
    sessions.create_session(db, me)
    _token(db, me)
    _token(db, me, "laptop", host="laptop")

    response = _change(client, registered, sign_out_apps="1")
    assert response.status_code == 303
    assert "every+linked+computer" in response.headers["location"].replace("%20", "+")
    assert _count(db, SessionRow, me.id) == 1
    assert _count(db, ApiToken, me.id) == 0
    assert cut == [me.id]
    assert client.get("/settings").status_code == 200


def test_an_administrators_reset_signs_the_account_out_everywhere(client, db, registered, cut):
    admin = db.scalars(select(User)).first()
    client.post("/auth/logout", follow_redirects=False)
    join(client, data={"name": "Sam", "email": "sam@shire.test",
                       "password": "potatoes-po-ta-toes"}, follow_redirects=False)
    sam = db.scalars(select(User).where(User.email == "sam@shire.test")).one()
    _token(db, sam)
    _token(db, sam, "laptop", host="laptop")
    _token(db, admin)  # somebody else's: untouched
    client.post("/auth/logout", follow_redirects=False)
    client.post("/auth/login", data={"email": registered["email"],
                                      "password": registered["password"]},
                follow_redirects=False)
    sessions.create_session(db, sam)

    response = client.post(f"/admin/users/{sam.id}/password", data={"password": NEW},
                           follow_redirects=False)
    assert response.status_code == 303
    assert _count(db, SessionRow, sam.id) == 0
    assert _count(db, ApiToken, sam.id) == 0
    assert _count(db, ApiToken, admin.id) == 1
    assert cut == [sam.id]


def test_the_pages_say_what_is_signed_out(client, db, registered):
    page = client.get("/settings").text
    box = page[page.index('name="sign_out_apps"') - 200:][:400]
    assert 'type="checkbox"' in box and "checked" not in box
    assert "Also sign out every app and linked computer" in page
    assert "Apps and linked computers stay signed in unless you tick the box below." in page
    me = db.scalars(select(User)).first()
    admin_page = client.get(f"/admin/users/{me.id}").text
    assert "every app and linked computer (their API tokens are revoked)" in admin_page
