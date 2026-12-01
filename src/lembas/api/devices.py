"""Finding this instance, and signing a device in to it.

- `GET /.well-known/lembas.json` -- what this is: LLeMbas, its version, the
  protocol and harness spec versions, and where to log in. Public on purpose:
  the LLeMbas CLI's `/login` asks for an address and nothing else, and this is how it
  tells a LLeMbas instance from any other web server before asking anybody to
  approve anything. It names no account and no model.
- `POST /api/device/code` and `POST /api/device/token` -- RFC 8628, for the
  device. No cookie and no token; the device code is the credential. A code
  may ask, besides `scope`, for `agent_scope`: a second token from the same
  approval, for the LLeMbas CLI an app runs beside itself; the token answer
  then carries `agent_token` and `agent_scope` too (`services/devices.py`).
- `GET /device` and `POST /device` -- the page a signed-in person approves or
  denies a device on. The cookie door, like every page.
"""

from __future__ import annotations

import logging
import time
from collections import deque
from typing import Any
from urllib.parse import quote

from fastapi import APIRouter, Form, HTTPException, Request, WebSocket, WebSocketDisconnect, status
from fastapi.responses import JSONResponse, RedirectResponse, Response

from lembas import __version__
from lembas.api.deps import Db, RequiredUser
from lembas.security import api_tokens, permissions
from lembas.services import audit, harness_spec, lifecycle, local_device
from lembas.services import devices as devices_service
from lembas.web import i18n
from lembas.web.templating import render

log = logging.getLogger(__name__)

router = APIRouter(tags=["devices"])

GRANT_DEVICE_CODE = "urn:ietf:params:oauth:grant-type:device_code"


def public_base(request: Request) -> str:
    """This instance's address as the caller reached it.

    The forwarded headers are honoured here because the answer is only ever
    handed back to whoever asked -- a spoofed one misleads only its own sender.
    """
    scheme = request.headers.get("x-forwarded-proto", "").split(",")[0].strip()
    host = request.headers.get("x-forwarded-host", "").split(",")[0].strip()
    scheme = scheme or request.url.scheme
    host = host or request.headers.get("host", "") or request.url.netloc
    return f"{scheme}://{host}"


@router.get("/.well-known/lembas.json")
async def discovery(request: Request) -> JSONResponse:
    from lembas.api.v1.services import connection_name
    from lembas.api.v2 import APP_API
    from lembas.services import branding, device_link

    base = public_base(request)
    # The name is on the sign-in page already, so saying it here tells nobody
    # anything new; `connection` is what a device calls this instance.
    name = branding.snapshot().name
    return JSONResponse(
        {
            "service": "lembas",
            "version": __version__,
            "name": name,
            "connection": connection_name(name),
            # 3, raised on purpose (harness spec `acp.md` *Versions*): a 1.x
            # LLeMbas CLI compares this for equality with 1, so its login is
            # refused here and it says which side to update. A 2.0 CLI reads
            # `protocols`.
            "protocol": device_link.PROTOCOL,
            "protocols": list(device_link.PROTOCOLS),
            # The oldest client of each kind this server works with; empty
            # while there is none (`device_link.MIN_CLIENTS`).
            "min_clients": dict(device_link.MIN_CLIENTS),
            "harness_spec": harness_spec.version(),
            "base_url": base,
            "api": {
                "openai": f"{base}/v1",
                "admin": f"{base}/api/v1/admin",
                "instance": f"{base}/api/v1/instance",
                # The app's door (JSON chats), and its version: a client
                # compares `app_api` and says plainly when it is too new.
                "app": f"{base}/api/v2",
            },
            "app_api": APP_API,
            "login": {
                "device": {
                    "code": f"{base}/api/device/code",
                    "token": f"{base}/api/device/token",
                    "verify": f"{base}/device",
                    # A code may ask for a second, agent token from the same
                    # approval (`agent_scope`); a client reads this before asking.
                    "agent_scope": True,
                }
            },
            "scopes": list(api_tokens.USER_SCOPES),
        },
        headers={"Cache-Control": "no-store"},
    )


# Codes asked for, per address, in the last ten minutes. A device login is a
# thing a person does a few times a year; a stream of them is somebody fishing
# for a code that a careless click will approve.
_ASKED: dict[str, deque[float]] = {}
CODES_PER_TEN_MINUTES = 10


def _too_many(ip: str) -> int:
    """Seconds until this address may ask for another code, else 0. Counts
    the asking."""
    now = time.monotonic()
    window = _ASKED.setdefault(ip, deque())
    while window and window[0] <= now - 600:
        window.popleft()
    if len(window) >= CODES_PER_TEN_MINUTES:
        return max(1, int(600 - (now - window[0])) + 1)
    window.append(now)
    return 0


async def _fields(request: Request) -> dict[str, Any]:
    """RFC 8628 posts a form; a program may as well send JSON. Both are read."""
    kind = request.headers.get("content-type", "")
    if "application/json" in kind:
        try:
            body = await request.json()
        except ValueError:
            body = {}
        return body if isinstance(body, dict) else {}
    form = await request.form()
    return {key: value for key, value in form.items() if isinstance(value, str)}


def _oauth_error(
    error: str, description: str = "", status_code: int = 400, *, retry_after: int = 0
) -> JSONResponse:
    body = {"error": error}
    if description:
        body["error_description"] = description
    headers = {"Cache-Control": "no-store"}
    if retry_after:
        headers["Retry-After"] = str(retry_after)
    return JSONResponse(body, status_code=status_code, headers=headers)


@router.post("/api/device/code")
async def device_code(request: Request, db: Db) -> JSONResponse:
    ip = request.client.host if request.client else ""
    if wait := _too_many(ip):
        return _oauth_error(
            "slow_down", "Too many device logins from this address.", 429, retry_after=wait
        )
    fields = await _fields(request)
    scopes = str(fields.get("scope") or "").split() or [api_tokens.SCOPE_MODELS]
    agent_scopes = str(fields.get("agent_scope") or "").split()
    row, raw = devices_service.start(
        db,
        client=str(fields.get("client_id") or fields.get("client") or ""),
        device_name=str(fields.get("device_name") or ""),
        device_host=str(fields.get("device_host") or ""),
        device_platform=str(fields.get("device_platform") or ""),
        scopes=scopes,
        agent_scopes=agent_scopes,
        ip=ip,
    )
    audit.record(
        "device.code",
        request=request,
        target_kind="device_code",
        target_id=row.id,
        summary=f"{row.device_name} ({row.client or 'unknown client'}) asked to sign in",
        detail={"host": row.device_host, "scopes": row.scopes_json,
                "agent_scopes": row.agent_scopes_json or []},
                db=db,
    )
    base = public_base(request)
    shown = devices_service.shown(row.user_code)
    return JSONResponse(
        {
            "device_code": raw,
            "user_code": shown,
            "verification_uri": f"{base}/device",
            "verification_uri_complete": f"{base}/device?code={quote(shown)}",
            "expires_in": int(devices_service.LIFETIME.total_seconds()),
            "interval": row.interval,
        },
        headers={"Cache-Control": "no-store"},
    )


@router.post("/api/device/token")
async def device_token(request: Request, db: Db) -> JSONResponse:
    fields = await _fields(request)
    if fields.get("grant_type") != GRANT_DEVICE_CODE:
        return _oauth_error("unsupported_grant_type")
    result = devices_service.poll(db, str(fields.get("device_code") or ""))
    if result.error:
        return _oauth_error(result.error)
    token = result.token
    from lembas.db.models import User

    user = db.get(User, token.user_id)
    audit.record(
        "device.token",
        user=user,
        request=request,
        target_kind="token",
        target_id=token.id,
        summary=f"{token.name} was signed in",
        detail={"host": token.device_host, "scopes": token.scopes_json,
                "agent_token": result.agent_token.id if result.agent_token else ""},
        db=db,
    )
    body: dict[str, Any] = {
        "access_token": result.raw,
        "token_type": "Bearer",
        "scope": " ".join(token.scopes_json or []),
        "account": {"email": user.email, "name": user.name} if user else {},
        "base_url": public_base(request),
    }
    if result.agent_token is not None:
        # The second token of the same approval: the agent's, for the CLI the
        # app runs beside itself. Only when the code asked for it.
        body["agent_token"] = result.agent_raw
        body["agent_scope"] = " ".join(result.agent_token.scopes_json or [])
    return JSONResponse(body, headers={"Cache-Control": "no-store"})


@router.delete("/api/v1/token")
async def sign_out(request: Request, db: Db) -> Response:
    """The token presented revokes itself: `lembas logout`. Any live token may,
    whatever its scopes -- giving up access needs none.

    A device that has just logged in again signs its old token out with
    `{"replaced_by": "<the new token>"}`: when that is a live token of the same
    account, the old one's agent chats go to the new one first, so a login
    again leaves one device, not an offline twin holding the chats."""
    header = request.headers.get("authorization", "")
    scheme, _, raw = header.partition(" ")
    found = api_tokens.resolve(db, raw.strip()) if scheme.lower() == "bearer" else None
    if found is None:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "That token is not valid.")
    token, user = found
    moved = 0
    successor = await _replaced_by(request, db)
    if successor is not None and successor[1].id == user.id:
        moved = api_tokens.hand_over(db, token, successor[0])
    api_tokens.revoke(db, token)
    from lembas.api.tokens import _drop_link

    await _drop_link(token.id)
    audit.record(
        "token.revoke",
        user=user,
        token=token,
        request=request,
        target_kind="token",
        target_id=token.id,
        summary=f"{token.name!r} ({token.prefix}…) signed itself out"
        + (f", its {moved} agent chat(s) to {successor[0].prefix}…" if moved and successor else ""),
        db=db,
    )
    return Response(status_code=status.HTTP_204_NO_CONTENT)


async def _replaced_by(request: Request, db: Db):
    """The live token a sign-out names as its successor, with its owner, or None.
    No body, a body that is not JSON, or a token that is not live: None."""
    try:
        body = await request.json()
    except Exception:
        return None
    raw = body.get("replaced_by") if isinstance(body, dict) else None
    return api_tokens.resolve(db, raw.strip()) if isinstance(raw, str) and raw.strip() else None


@router.websocket("/api/devices/link")
async def device_link_socket(websocket: WebSocket) -> None:
    """A linked device dials in. Bearer token with the `link` scope, in
    the header; never a cookie, so no Origin to check -- a page cannot set the
    header. LLeMbas is the ACP client on it: see services/device_link.py."""
    import asyncio
    import contextlib

    from lembas.db.session import session_scope
    from lembas.services import device_link

    header = websocket.headers.get("authorization", "")
    scheme, _, raw = header.partition(" ")
    with session_scope() as db:
        found = api_tokens.resolve(db, raw.strip()) if scheme.lower() == "bearer" else None
        allowed = (
            found is not None
            and api_tokens.SCOPE_LINK in (found[0].scopes_json or [])
            and api_tokens.may_hold(db, found[1], api_tokens.SCOPE_LINK)
        )
        if found is not None:
            token, user = found
            token_id, user_id, name, email = token.id, user.id, token.name, user.email
            if allowed:
                # A link is a use of the token: when, from where, and by which
                # program (its `User-Agent`), for the Devices list.
                api_tokens.note_use(token, websocket)
    if not allowed:
        # Accepted and closed with the refusal code, so the device can tell "this
        # token is done" (stop dialling) from "the network dropped" (dial again).
        await websocket.accept()
        await websocket.close(code=device_link.CLOSE_REFUSED, reason="not allowed to link")
        return

    await websocket.accept()
    link = device_link.Link(
        token_id=token_id,
        user_id=user_id,
        name=name,
        send_text=websocket.send_text,
        close=lambda code, reason: websocket.close(code=code, reason=reason),
    )
    await device_link.register(link)
    # Before the reader starts, so before the device can announce anything: a
    # session deleted here while it was away is a tombstone again.
    device_link.tombstone_pending(link)
    audit.record("device.link", actor_label=email, summary=f"{name} linked",
                 target_kind="token", target_id=token_id)

    async def reader() -> None:
        try:
            while True:
                text = await websocket.receive_text()
                # One malformed message is that message's problem, not the
                # link's: a device sending a list where an object goes, or a
                # string where a number does, must not end the link and send
                # every reply in flight into the relink wait.
                try:
                    await link.receive(text)
                # ArithmeticError: `1e999` is valid JSON to Python and
                # reads as inf, which a conversion further in may refuse.
                except (AttributeError, TypeError, ValueError, KeyError, ArithmeticError):
                    log.warning("device %s sent a message that could not be read", name,
                                exc_info=True)
        except (WebSocketDisconnect, RuntimeError):
            return

    reading = asyncio.create_task(reader())
    try:
        # The device speaks first: hello, with its protocol and its limits.
        for _ in range(int(device_link.HELLO_WAIT * 10)):
            if link.hello or reading.done():
                break
            await asyncio.sleep(0.1)
        if link.closed or lifecycle.stopping():
            # Replaced by a newer link, or the instance is stopping, while the
            # hello was awaited: that close has been sent, and it is the reason.
            return
        # A 1.x CLI (protocol 1 or 2) is refused with the code it reads as
        # "stop dialling" and what to do about it; so is a hello that never came.
        if device_link.hello_protocol(link.hello) not in device_link.PROTOCOLS:
            await websocket.close(
                code=device_link.CLOSE_PROTOCOL, reason=device_link.PROTOCOL_REFUSAL
            )
            return
        await device_link.handshake(link)
        # The deletes it missed: beside the reading, never in its way --
        # each one waits on the device's answer, which the reader delivers.
        sending = asyncio.create_task(device_link.send_pending_deletes(link))
        # ... and what its harness did by itself while this instance was not
        # listening, for the few chats it most likely happened in.
        catching = asyncio.create_task(device_link.catch_up(link))
        # ... and a word every twenty seconds, so silence means something.
        pinging = asyncio.create_task(device_link.keep_alive(link))
        try:
            await reading
        finally:
            sending.cancel()
            catching.cancel()
            pinging.cancel()
    except Exception:  # one device's link, not the app
        log.warning("device link for %s ended badly", name, exc_info=True)
    finally:
        reading.cancel()
        with contextlib.suppress(BaseException):
            await reading
        device_link.unregister(link)
        audit.record("device.unlink", actor_label=email, summary=f"{name} unlinked",
                     target_kind="token", target_id=token_id)


@router.get("/api/devices/{token_id}/browse")
async def browse_device(
    request: Request, db: Db, user: RequiredUser, token_id: str, path: str = ""
):
    """A directory on one of this person's linked devices, as the fragment the
    composer's directory dialog swaps in -- the SSH picker's twin.

    LLeMbas cannot look at a device's disk: it asks the device
    (`_lembas/directories`), which answers only inside its own remote roots and
    says of each directory whether it would open a session there. A device
    whose CLI does not know `_lembas/directories` answers "method not found";
    the dialog then says so and a typed path still works.
    """
    from lembas.services import device_link, directories

    token = directories.owned_device(db, user, token_id)
    if token is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, i18n.t("No such device."))
    found = await directories.browse(db, user, token, path)
    link = device_link.link_for(token.id)
    # A device that allows no folder at all says so where one would be
    # chosen. Its hello's `limits.roots` is what says it: empty when its
    # `remote.roots` is, or when remote work is off and only what its terminal
    # shares can be reached. Not "the roots it lists do not exist", which the
    # empty listing below says on its own.
    no_roots = link is not None and not path.strip() and not link.roots
    return render(
        request,
        "agents/_device_browse.html",
        {
            "no_roots": no_roots,
            "local": local_device.is_local(token.device_host, link.host if link else ""),
            "here": found["path"],
            "parent": found["parent"],
            "accepted": found["accepted"],
            "reason": found["reason"],
            # The model last used in this directory, when the person still
            # has it (harness spec 3.9.0): what a chat started here starts on.
            "model": found["model"],
            "entries": found["entries"],
            "error": _browse_error(found),
        },
    )


def _browse_error(found: dict[str, Any]) -> str:
    from lembas.services import directories

    if found["code"] in directories.ERRORS:
        return i18n.t(directories.ERRORS[found["code"]])
    return found["error"]


@router.get("/api/devices/{token_id}/directory-model")
async def directory_model(db: Db, user: RequiredUser, token_id: str, path: str = ""):
    """The model a new agent chat in this directory of this device starts on
    when the person chooses none (harness spec 3.9.0): `{"model": {id, ref, name}}`
    or `{"model": null}` -- nothing remembered, a model the person no longer
    has, an older or absent device. The composer shows it as the choice the
    chat starts from; `POST /api/chats/start` asks again and decides."""
    from lembas.services import directories

    token = directories.owned_device(db, user, token_id)
    if token is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, i18n.t("No such device."))
    from lembas.services import chat as chat_service

    row = await directories.model_for(db, user, token.id, path.strip())
    return {
        # `ref` names the one row (`provider/model`): two connections may
        # serve the id, and the device remembers which.
        "model": {"id": row.model_id, "ref": chat_service.model_ref(row),
                  "name": row.display_name or row.model_id}
        if row is not None
        else None
    }


# What `/` and `@` offer from a linked device is `services/menus.py`, shared
# with `/api/v2` (`api/v2/menus.py`): these two routes are the page's door.
@router.get("/api/devices/{token_id}/files")
async def device_files(
    request: Request,
    db: Db,
    user: RequiredUser,
    token_id: str,
    q: str = "",
    chat_id: str = "",
    cwd: str = "",
):
    """What `@` offers from a linked device (capability `files`), as the
    composer's list. See `menus.device_files`."""
    from lembas.services import menus

    found = await menus.device_files(db, user, token_id, q=q, chat_id=chat_id, cwd=cwd)
    return render(
        request,
        "chat/_device_files.html",
        {"files": found.files, "error": found.error, "device": found.device},
    )


@router.get("/api/devices/{token_id}/commands")
async def device_commands(
    db: Db, user: RequiredUser, token_id: str, chat_id: str = "", cwd: str = ""
) -> JSONResponse:
    """The `/` commands a linked device offers here (capability
    `commands`). See `menus.device_commands`."""
    from lembas.services import menus

    commands, device = await menus.device_commands(db, user, token_id, chat_id=chat_id, cwd=cwd)
    return JSONResponse(
        {"commands": commands, "device": device}, headers={"Cache-Control": "no-store"}
    )


def _may_approve(db, user) -> bool:
    return permissions.has(db, user, "api.use")


@router.get("/device")
async def device_page(request: Request, db: Db, user: RequiredUser, code: str = ""):
    row = devices_service.pending(db, code) if code else None
    return render(
        request,
        "device.html",
        {
            "code": devices_service.shown(code) if code else "",
            "row": row,
            "looked": bool(code),
            "allowed": _may_approve(db, user),
            "scope_label": api_tokens.scope_label,
        },
    )


@router.post("/device")
async def device_decide(
    request: Request,
    db: Db,
    user: RequiredUser,
    code: str = Form(...),
    decision: str = Form(...),
) -> Response:
    if not _may_approve(db, user):
        raise HTTPException(
            status.HTTP_403_FORBIDDEN, i18n.t("You may not sign devices in to this instance.")
        )
    row = devices_service.pending(db, code)
    if row is None:
        return RedirectResponse(
            f"/device?code={quote(code)}", status_code=status.HTTP_303_SEE_OTHER
        )
    if decision == "approve":
        devices_service.approve(db, row, user)
        audit.record(
            "device.approve",
            user=user,
            request=request,
            target_kind="device_code",
            target_id=row.id,
            summary=f"approved {row.device_name} on {row.device_host or 'an unnamed host'}",
            detail={"scopes": row.scopes_json, "agent_scopes": row.agent_scopes_json or [],
                    "from": row.ip},
                    db=db,
        )
        message = i18n.t("Approved. The device is signing in now; you can close this page.")
    else:
        devices_service.deny(db, row)
        audit.record(
            "device.deny",
            user=user,
            request=request,
            target_kind="device_code",
            target_id=row.id,
            summary=f"denied {row.device_name}",
            db=db,
        )
        message = i18n.t("Denied. The device was not signed in.")
    return RedirectResponse(
        f"/settings?tab=devices&saved={quote(message)}#devices",
        status_code=status.HTTP_303_SEE_OTHER,
    )


@router.get("/api/chats/{chat_id}/shown/{shown_id}")
async def shown_file(
    request: Request,
    db: Db,
    user: RequiredUser,
    chat_id: str,
    shown_id: str,
    page: bool = False,
    still: bool = False,
    inline: bool = False,
) -> Response:
    """A file a linked device showed in this chat (`_lembas/show`), as the
    device sent it: plain text, which the viewer draws. `?page=1` on an HTML
    file is the page itself, for the viewer's frame -- under the sealed policy
    (`security/sealed.py`), so it reaches neither this application nor the
    network."""
    from lembas.db.models import Chat
    from lembas.security import sealed
    from lembas.services import shown

    chat = db.get(Chat, chat_id)
    row = shown.get(db, chat_id, shown_id) if chat is not None and chat.user_id == user.id else None
    if row is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, i18n.t("That file is not here any more."))
    if page and row.kind == "html":
        if still or inline:
            # The frame in the conversation: rebuilt and drawn at once, or as
            # it is once its person pressed Run (`api/tree.shown_frame`).
            from lembas.api.tree import shown_frame

            return shown_frame(
                request, row.name, shown.text_of(db, row), still=still, inline=inline
            )
        return Response(
            shown.text_of(db, row), media_type="text/html; charset=utf-8", headers=sealed.headers()
        )
    return Response(
        shown.text_of(db, row),
        media_type="text/plain; charset=utf-8",
        headers={
            "X-Content-Type-Options": "nosniff",
            "Content-Security-Policy": "default-src 'none'; sandbox",
            "Cache-Control": "private, max-age=3600",
        },
    )


__all__ = ["public_base", "router", "shown_file"]
