"""What the server promises a client about its connection.

One list for the CLI, the apps and the editors to build against:

- a link replaced by a newer one of the same device token is closed with
  4409, which a device does not dial again on; a token that is refused, with
  4403; an instance that is stopping, with 1001 (tests/test_shutdown.py);
- a refused token is never sent `initialize` -- the socket is accepted only
  so that the close code can be read, which a failed upgrade does not carry;
- a linked device is sent `_lembas/ping` every twenty seconds;
- a token's last use records the program's `User-Agent`, shown under Devices
  and nowhere in `/api/v2`;
- every 429 says `Retry-After`.
"""

from __future__ import annotations

import asyncio
import json

import pytest
from sqlalchemy import select
from starlette.websockets import WebSocketDisconnect

from lembas.db.models import ApiToken
from lembas.security import api_tokens
from lembas.services import device_link

from .test_device_link import _clean, _device, _hello, _wait_linked  # noqa: F401


def _link(token_id: str, closed: list) -> device_link.Link:
    async def close(code, reason):
        closed.append((code, reason))

    async def send_text(text):
        return None

    return device_link.Link(
        token_id=token_id, user_id="u", name="laptop", send_text=send_text, close=close
    )


def test_a_replaced_link_is_closed_with_its_own_code():
    closed: list = []
    older, newer = _link("t1", closed), _link("t1", [])

    async def scenario():
        await device_link.register(older)
        await device_link.register(newer)

    try:
        asyncio.run(scenario())
        assert [code for code, _ in closed] == [4409]
        assert device_link.CLOSE_REPLACED == 4409
        # Not the refusal, which says "sign in again"; not a plain close,
        # which says "dial again".
        assert device_link.CLOSE_REPLACED not in (device_link.CLOSE_REFUSED, 1000, 1001)
        assert older.closed and device_link.link_for("t1") is newer
    finally:
        device_link.LINKS.pop("t1", None)


def test_a_refused_token_is_closed_with_4403_and_never_initialised(client, db, registered):
    """Accepted and closed, so the code can be read -- and nothing in between:
    a device says "linked" once `initialize` has been asked of it, and a
    refused one must never be asked."""
    with client.websocket_connect(
        "/api/devices/link", headers={"Authorization": "Bearer lmb_not-a-token"}
    ) as ws, pytest.raises(WebSocketDisconnect) as closed:
        ws.receive_text()
    assert closed.value.code == device_link.CLOSE_REFUSED == 4403


def test_a_token_without_the_link_scope_is_refused_the_same_way(client, db, registered):
    _, raw = _device(db, scopes=("models",))
    with client.websocket_connect(
        "/api/devices/link", headers={"Authorization": f"Bearer {raw}"}
    ) as ws:
        ws.send_text(json.dumps({"jsonrpc": "2.0", "method": "_lembas/hello",
                                 "params": {"protocol": 3}}))
        with pytest.raises(WebSocketDisconnect) as closed:
            ws.receive_text()
    assert closed.value.code == 4403


def test_an_accepted_device_is_initialised_and_its_program_recorded(client, db, registered):
    token_id, raw = _device(db)
    agent = "llembas-cli/2.0.0"
    with client.websocket_connect(
        "/api/devices/link", headers={"Authorization": f"Bearer {raw}", "User-Agent": agent}
    ) as ws:
        _hello(ws)  # asserts the `initialize` that follows the hello
        _wait_linked(token_id)
    db.expire_all()
    token = db.get(ApiToken, token_id)
    assert token.last_used_agent == agent
    assert token.last_used_at is not None


def test_a_linked_device_is_pinged():
    sent: list[dict] = []

    async def send_text(text):
        sent.append(json.loads(text))

    async def close(code, reason):
        return None

    link = device_link.Link(
        token_id="t2", user_id="u", name="laptop", send_text=send_text, close=close
    )

    async def scenario():
        pinging = asyncio.create_task(device_link.keep_alive(link, every=0.02))
        await asyncio.sleep(0.15)
        link.closed = True
        await asyncio.wait_for(pinging, 2)

    asyncio.run(scenario())
    assert len(sent) >= 2
    # A notification: no id, so nothing is answered -- and a device that does
    # not know the method ignores it.
    assert sent[0] == {"jsonrpc": "2.0", "method": "_lembas/ping", "params": {}}
    assert device_link.PING_SECONDS == 20.0


def test_the_program_a_token_was_last_used_by_is_kept_clean(client, db, registered):
    _, raw = _device(db, scopes=("models",))
    hostile = "llembas-nvim/1.0.0 <script>alert(1)</script>\t" + "x" * 400
    response = client.get(
        "/v1/models", headers={"Authorization": f"Bearer {raw}", "User-Agent": hostile}
    )
    assert response.status_code == 200
    db.expire_all()
    token = db.scalar(select(ApiToken).where(ApiToken.token_hash == api_tokens.hash_token(raw)))
    assert token.last_used_agent.startswith("llembas-nvim/1.0.0 <script>")
    assert len(token.last_used_agent) == 200 and "\t" not in token.last_used_agent

    # Under Devices it is text, never markup.
    page = client.get("/settings").text
    assert "llembas-nvim/1.0.0 &lt;script&gt;" in page
    assert "<script>alert(1)</script>" not in page


def test_a_use_that_names_no_program_keeps_the_last_one(db, registered):
    class Connection:
        client = None

        def __init__(self, agent):
            self.headers = {"user-agent": agent} if agent else {}

    _, raw = _device(db)
    token = db.scalar(select(ApiToken).where(ApiToken.token_hash == api_tokens.hash_token(raw)))
    api_tokens.note_use(token, Connection("llembas-desktop/1.0.0"))
    api_tokens.note_use(token, Connection(""))
    assert token.last_used_agent == "llembas-desktop/1.0.0"


def test_the_program_is_in_no_app_api_shape(client, db, registered):
    """`/api/v2` is a pinned contract: the new column stays out of it."""
    import pathlib

    from lembas.api import v2

    for path in pathlib.Path(v2.__file__).parent.glob("*.py"):
        assert "last_used_agent" not in path.read_text(encoding="utf-8"), path.name


def test_too_many_device_logins_says_when_to_come_back(client, db):
    from lembas.api import devices as devices_api

    devices_api._ASKED.clear()
    try:
        for _ in range(devices_api.CODES_PER_TEN_MINUTES):
            assert client.post("/api/device/code", json={"device_name": "x"}).status_code == 200
        refused = client.post("/api/device/code", json={"device_name": "x"})
        assert refused.status_code == 429
        assert 1 <= int(refused.headers["Retry-After"]) <= 601
    finally:
        devices_api._ASKED.clear()


def test_a_busy_account_is_told_to_wait_on_v1():
    from lembas.api.v1._common import BUSY_RETRY_AFTER, error_response

    refused = error_response(429, "busy", "rate_limit_error", retry_after=BUSY_RETRY_AFTER)
    assert refused.headers["Retry-After"] == str(BUSY_RETRY_AFTER)
    assert "Retry-After" not in error_response(400, "no").headers


def test_every_stream_says_something_inside_fifteen_seconds():
    """A client opens a stream again after 45 s of silence. The silence after
    which each stream sends its comment, plus the longest step it sleeps for,
    stays inside the promise."""
    from lembas.api import chats as page_stream
    from lembas.api.v2 import chats as activity
    from lembas.api.v2 import schedules as events
    from lembas.services import generation, sse

    within = sse.KEEPALIVE_WITHIN
    assert within == 15.0
    assert within >= events.KEEPALIVE_SECONDS + events.EVENT_POLL_SECONDS
    assert within >= sse.KEEPALIVE_AFTER + activity.ACTIVITY_POLL
    assert within >= page_stream.KEEPALIVE_AFTER + generation.RENDER_INTERVAL


def test_discovery_says_the_oldest_clients_it_works_with(client):
    """`min_clients`: always there and always an object -- empty while no
    client is too old -- so a client reads one shape from every server."""
    import re

    body = client.get("/.well-known/lembas.json").json()
    assert isinstance(body["min_clients"], dict)
    assert body["min_clients"] == device_link.MIN_CLIENTS

    version = re.compile(r"\d+\.\d+\.\d+(-beta\.\d+)?")
    for product, floor in device_link.MIN_CLIENTS.items():
        assert product in device_link.CLIENT_PRODUCTS, product
        assert version.fullmatch(floor), (product, floor)
    assert device_link.CLIENT_PRODUCTS == (
        "cli", "desktop", "android", "nvim", "vscode", "term", "tty"
    )


def test_every_client_product_the_spec_names_is_known():
    """`connection.json` `products` (spec 3.15.0 adds `term`, LLeMbas TERM,
    and keeps `tty` for the terminal's releases before the rename): every
    product but the server is one `min_clients` may name."""
    from lembas.services import harness_spec

    products = harness_spec._json("connection.json")["products"]
    assert {"term", "tty"} <= set(products)
    assert set(products) - {"server"} <= set(device_link.CLIENT_PRODUCTS)


def test_a_floor_that_is_not_a_version_would_be_caught():
    """The check above, shown to bite: the table is data somebody edits."""
    import re

    version = re.compile(r"\d+\.\d+\.\d+(-beta\.\d+)?")
    assert version.fullmatch("2.1.0") and version.fullmatch("1.0.0-beta.4")
    assert not version.fullmatch("2.1") and not version.fullmatch("v2.1.0")
    assert not version.fullmatch("latest")
