"""What a review of the doors found: sign-in from another site, the time an
unknown address takes, a token whose holder lost the API, a page that held
the event loop, addresses that are neither private nor public, a path walked
with dots, a redirect given by a form field, and shares left behind."""

from __future__ import annotations

import time

import pytest
from sqlalchemy import select

from lembas.db.models import (
    GRANTEE_GROUP,
    TOKEN_DEVICE,
    Connection,
    Group,
    Model,
    NodeShare,
    User,
)
from lembas.security import api_tokens, hardening, identity
from lembas.services import custom_tools, fetch, fs, html_pages, settings_store
from lembas.services.crypto import encrypt
from tests.conftest import join

SAM = {"name": "Sam", "email": "sam@shire.test", "password": "second-breakfast"}


@pytest.fixture(autouse=True)
def _fresh_limits():
    hardening.reset_throttles()
    api_tokens.reset_rates()
    yield


# --- Signing in from another site ---------------------------------------------------
def test_a_sign_in_posted_from_another_site_is_refused(client, db, registered):
    """A foreign page that posts its own credentials would leave the reader
    signed in as somebody else. There is no cookie yet for the check to see."""
    client.cookies.clear()
    r = client.post(
        "/auth/login",
        data={"email": registered["email"], "password": registered["password"]},
        headers={"Origin": "https://evil.example"},
        follow_redirects=False,
    )
    assert r.status_code == 403
    assert "set-cookie" not in r.headers


def test_a_sign_in_from_this_site_or_from_a_program_still_works(client, db, registered):
    for headers in ({"Origin": "http://testserver"}, {}):
        client.cookies.clear()
        r = client.post(
            "/auth/login",
            data={"email": registered["email"], "password": registered["password"]},
            headers=headers,
            follow_redirects=False,
        )
        assert r.status_code == 303, headers


@pytest.mark.parametrize("path", ["/auth/register", "/setup", "/invite/anything"])
def test_the_other_forms_that_sign_in_are_checked_too(client, db, registered, path):
    client.cookies.clear()
    r = client.post(path, data={}, headers={"Origin": "https://evil.example"})
    assert r.status_code == 403


# --- An unknown address takes as long as a known one ----------------------------------
def test_an_unknown_address_is_checked_against_a_hash_all_the_same(db, registered, monkeypatch):
    checked = []
    real = identity.verify_password

    def counting(password, password_hash):
        checked.append(password_hash)
        return real(password, password_hash)

    monkeypatch.setattr(identity, "verify_password", counting)
    provider = identity.LocalProvider()
    assert provider.authenticate(db, "nobody@shire.test", "whatever-it-is") is None
    assert provider.authenticate(db, registered["email"], "not-the-password") is None
    assert len(checked) == 2
    # And the hash that stands in for nobody opens for nothing.
    assert provider.authenticate(db, "nobody@shire.test", "") is None
    assert provider.authenticate(db, registered["email"], registered["password"]) is not None


# --- A token whose holder may no longer use the API -------------------------------------
def test_a_live_token_stops_with_the_permission(client, db, registered):
    settings_store.update(db, {"default_permissions": {"api.use": True}})
    join(client, SAM)
    sam = db.scalar(select(User).where(User.email == SAM["email"]))
    _token, raw = api_tokens.create(
        db, sam, name="LLeMbas CLI on device-1", scopes=["link"], kind=TOKEN_DEVICE,
        device_host="device-1",
    )
    auth = {"Authorization": f"Bearer {raw}"}
    assert client.get("/v1/usage", headers=auth).status_code == 200

    settings_store.update(db, {"default_permissions": {"api.use": False}})
    assert client.get("/v1/usage", headers=auth).status_code == 403
    r = client.put(
        "/v1/me/personalization", headers=auth, json={"enabled": True, "instructions": "x"}
    )
    assert r.status_code == 403


# --- A page of tags that never close -------------------------------------------------------
@pytest.mark.parametrize("piece", ["<title>", "<svg>", "<script>", "<head>x", "<style ", "<title "])
def test_reducing_a_page_of_unclosed_tags_is_quick(piece):
    page = piece * 40_000
    started = time.monotonic()
    fetch.html_to_text(page)
    fetch.html_to_markdown(page, "")
    assert time.monotonic() - started < 2


def test_the_reduction_reads_as_it_did():
    title, text = fetch.html_to_text(
        "<html><HEAD><title lang=en>A  <b>T</b></TITLE><style>p{}</style></head>"
        "<body><p>Hi</p><SCRIPT>bad()</SCRIPT><svg><path/></svg>there"
        "<script>never closed</body>"
    )
    assert title == "A T"
    assert "Hi" in text and "there" in text
    assert "bad()" not in text and "p{}" not in text
    assert fetch.page_title("<titles>no</titles>") == ""
    assert fetch.page_title("<title>İstanbul</title>") == "İstanbul"
    # A character whose lower case is longer must not shift what is cut out.
    _t, text = fetch.html_to_text("İİİİ<script>gone()</script>kept")
    assert "gone" not in text and "kept" in text


def test_a_page_s_own_title_is_found_without_a_pattern():
    assert html_pages._title("", "<html><title> A   page </title></html>") == "A page"
    started = time.monotonic()
    html_pages._title("", "<title>" * 40_000)
    assert time.monotonic() - started < 2


# --- Neither private nor public --------------------------------------------------------------
@pytest.mark.parametrize(
    "address",
    [
        "100.64.0.1",           # the shared range of carriers and overlay networks
        "100.100.100.200",      # where one cloud keeps its metadata
        "fec0::1",              # site-local, the old private IPv6
        "::ffff:100.64.0.1",    # the same, written as IPv6
        "64:ff9b::7f00:1",      # loopback through a translator's prefix
        "198.18.0.1",
    ],
)
def test_addresses_that_are_not_the_internet_are_refused(address):
    assert not fetch._is_public(address)
    host = f"[{address}]" if ":" in address else address
    with pytest.raises(fetch.FetchError, match="private or local"):
        fetch.check_url(f"http://{host}/")


@pytest.mark.parametrize("address", ["8.8.8.8", "::ffff:8.8.8.8", "2606:4700:4700::1111"])
def test_public_addresses_still_pass(address):
    assert fetch._is_public(address)


# --- A custom tool's argument stays in its place ------------------------------------------------
def _spec():
    return custom_tools.HttpSpec(
        slug="users",
        label="Users",
        method="GET",
        url_template="https://api.test/v1/users/{{id}}/public",
        parameters={
            "type": "object",
            "properties": {"id": {"type": "string"}},
            "required": ["id"],
        },
    )


@pytest.mark.parametrize("dots", ["..", "."])
def test_an_argument_of_dots_cannot_walk_the_path(dots):
    import httpx

    url = custom_tools.fill_url(_spec(), {"id": dots})
    assert httpx.URL(url).raw_path.startswith(b"/v1/users/%2E")
    assert custom_tools.fill_url(_spec(), {"id": "a.b"}) == "https://api.test/v1/users/a.b/public"


# --- Where a form may send the browser back to -----
def test_making_a_model_the_default_returns_only_to_this_administration(client, db, registered):
    connection = Connection(
        name="Test", base_url="http://127.0.0.1:1", api_key_encrypted=encrypt("")
    )
    db.add(connection)
    db.commit()
    model = Model(connection_id=connection.id, model_id="one", display_name="One", position=0)
    db.add(model)
    db.commit()
    for back in ("https://evil.example/", "//evil.example/", "/\\evil.example"):
        r = client.post(
            f"/admin/models/{model.id}/default", data={"back": back}, follow_redirects=False
        )
        assert r.status_code == 303
        assert r.headers["location"].startswith(f"/admin/models/{model.id}"), back
    r = client.post(
        f"/admin/models/{model.id}/default", data={"back": "/admin/models?x=1"},
        follow_redirects=False,
    )
    assert r.headers["location"] == "/admin/models?x=1"


# --- A group's shares go with the group -----
def test_deleting_a_group_removes_what_was_shared_with_it(client, db, registered):
    me = db.scalar(select(User))
    group = Group(name="Readers", permissions_json={})
    db.add(group)
    db.commit()
    home = fs.home_of(db, me)
    gid = group.id
    fs.share(db, home, GRANTEE_GROUP, gid, "ro", by=me)
    db.commit()
    assert db.scalar(select(NodeShare).where(NodeShare.grantee_id == gid)) is not None

    r = client.post(f"/admin/groups/{gid}/delete", follow_redirects=False)
    assert r.status_code == 303
    db.expire_all()
    assert db.scalar(select(NodeShare).where(NodeShare.grantee_id == gid)) is None
