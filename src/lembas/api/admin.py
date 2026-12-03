"""Administration: connections -- their provider type, keys, currency, health,
balance and models -- and the instance's general settings."""

from __future__ import annotations

import logging
import re
from datetime import UTC, datetime
from urllib.parse import quote

from fastapi import APIRouter, Form, HTTPException, Request, Response, status
from fastapi.responses import RedirectResponse
from sqlalchemy import func, select
from sqlalchemy.orm import Session as DBSession

from lembas.api.deps import AdminUser, Db
from lembas.db.models import Connection, Model, guess_kind
from lembas.db.models.connection import DEFAULT_CURRENCY, PROVIDER_PATTERN
from lembas.services import chat as chat_service
from lembas.services import data_groups, settings_store
from lembas.services.crypto import UNCHANGED_SENTINEL, decrypt, encrypt, mask
from lembas.services.llm import balance as balance_service
from lembas.services.llm import capabilities as capabilities_service
from lembas.services.llm import detect as detect_service
from lembas.services.llm import health as health_service
from lembas.services.llm import providers
from lembas.services.llm.openai_client import Endpoint, LLMError, context_from, list_models
from lembas.services.media import store as media_store
from lembas.web import i18n
from lembas.web.templating import render

log = logging.getLogger(__name__)

router = APIRouter(prefix="/admin", tags=["admin"])


def _connection(db: DBSession, connection_id: str) -> Connection:
    connection = db.get(Connection, connection_id)
    if connection is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, i18n.t("That connection no longer exists."))
    return connection


def _connections(db: DBSession) -> list[Connection]:
    return list(db.scalars(select(Connection).order_by(Connection.position, Connection.name)))


@router.get("")
async def admin_home(user: AdminUser):
    return RedirectResponse("/admin/general", status_code=status.HTTP_303_SEE_OTHER)


def _pyodide_state() -> dict:
    from lembas.api.admin_brand import pyodide_state

    return pyodide_state()


def _pages_state(db: DBSession) -> dict:
    """HTML pages in answers: which models the instance offers them on, and
    how many that is as things stand."""
    from lembas.services import html_pages

    able, everything = html_pages.model_counts(db)
    return {
        "pages_models": html_pages.models_scope(db),
        "pages_able": able,
        "pages_all": everything,
    }


@router.get("/general")
async def general_page(
    request: Request, db: Db, user: AdminUser, saved: str = "", error: str = ""
):
    return render(
        request,
        "admin/general.html",
        {
            "values": settings_store.get_group(db),
            "languages": i18n.LANGUAGES,
            "currencies": tuple(settings_store.CURRENCIES),
            "currency": settings_store.currency(db),
            "saved": saved,
            # The logo and Web Push forms (api/admin_brand.py) say what
            # happened in words, as `back()` does everywhere else.
            "said": saved if saved not in ("", "1", "true") else "",
            "pyodide": _pyodide_state(),
            "error": error,
            **_pages_state(db),
        },
    )


@router.post("/general")
async def save_general(
    db: Db,
    user: AdminUser,
    instance_name: str = Form(""),
    personalization_enabled: bool = Form(False),
    language: str = Form(""),
    system_prompt: str = Form(""),
    compact_threshold: int = Form(95),
    max_chat_rounds: int = Form(5),
    temporary_lifetime_minutes: int = Form(60),
    instance_mode: str = Form(""),
    currency: str = Form(""),
) -> Response:
    """Save instance settings.

    Unchecked checkboxes are simply absent from a form post, which is why the
    booleans default to False here -- that absence *is* the "off" signal.
    """
    # Validated rather than trusted, and an empty or unknown value keeps what is
    # stored: a form that predates the field, or a typo in a scripted POST, must
    # not flip what the instance is.
    mode = instance_mode if instance_mode in settings_store.INSTANCE_MODES else None
    if mode is None:
        mode = settings_store.instance_mode(db)
    settings_store.update(
        db,
        {
            "instance_mode": mode,
            # Absent or unknown keeps what is stored, as the mode does.
            "currency": (
                currency.upper()
                if currency.upper() in settings_store.CURRENCIES
                else settings_store.currency(db)
            ),
            "instance_name": " ".join(instance_name.split())[:60],
            "personalization_enabled": personalization_enabled,
            # Validated rather than trusted: a code this release does not have
            # would leave every page in a language nobody chose.
            "language": i18n.known(language),
            "system_prompt": system_prompt.strip()[:8000],
            # 0 is "never"; anything else is clamped into a band where it can
            # do some good. 100 is useless -- you cannot compact after
            # overflowing -- and below 50 it fires while there is plenty left.
            "compact_threshold": (
                0 if compact_threshold <= 0 else min(max(compact_threshold, 50), 99)
            ),
            # Floor of 0, not 1: zero is how "no ceiling" is said, and the loop
            # falls back to a runaway backstop rather than to this number.
            "max_chat_rounds": min(max(max_chat_rounds, 0), 100),
            "temporary_lifetime_minutes": min(
                max(temporary_lifetime_minutes, 0), chat_service.TEMPORARY_LIFETIME_MAX_MINUTES
            ),
        },
    )
    # The instance default is cached at process level, exactly as branding is, so
    # the one module that writes it is the one that drops the cache.
    i18n.forget()
    from lembas.services import branding

    branding.forget()
    log.info("general settings saved by %s", user.email)
    return RedirectResponse("/admin/general?saved=1", status_code=status.HTTP_303_SEE_OTHER)


def _row_context(db: DBSession, connection: Connection) -> dict:
    """What `_connection_row.html` reads besides the connection: the masked keys
    (rule 5: never the keys themselves), the choices, and the type's facts."""
    return {
        "masked": mask(decrypt(connection.api_key_encrypted)),
        "masked_billing": mask(decrypt(connection.billing_key_encrypted or "")),
        "model_count": sum(1 for m in connection.models if m.enabled),
        "unchanged": UNCHANGED_SENTINEL,
        "data_group_choices": data_groups.instance_groups(db),
        "provider_types": providers.TYPES,
        "currencies": tuple(settings_store.CURRENCIES),
        "has_balance": balance_service.available(connection.provider_type),
        # The form's region choice and its warning for a key of another
        # product; the stored key is judged here, never sent.
        "regions": _regions(),
        "key_rules": _key_rules(),
        "key_mismatch": providers.key_mismatch(
            connection.provider_type, decrypt(connection.api_key_encrypted)
        ),
        "interactive_only": providers.interactive_only(
            connection.provider_type, connection.base_url
        ),
        # Its media besides chat (`services/media/store.py`): the two
        # switches and one row per model, stored, offered or blank.
        "media_supported": media_store.supported(connection.provider_type, connection.base_url),
        "media": media_store.of(connection),
        "media_rows": media_store.form_rows(connection),
        "subscription": providers.subscription(connection.provider_type, connection.base_url),
        # A ComfyUI or a speech server: no chat models, and its own options.
        "chat": providers.serves_chat(connection.provider_type),
        "options": media_store.type_options(connection),
    }


def _regions() -> dict[str, list[dict[str, str]]]:
    """Per provider type that has them, the addresses its form offers."""
    return {
        kind.id: [{"label": i18n.t(r.label), "url": r.base_url} for r in kind.regions]
        for kind in providers.TYPES.values()
        if kind.regions
    }


def _key_rules() -> dict[str, dict[str, str]]:
    """Per provider type, what its keys start with or never start with."""
    return {
        kind.id: {"prefix": kind.key_prefix, "not": kind.key_not_prefix}
        for kind in providers.TYPES.values()
        if kind.key_prefix or kind.key_not_prefix
    }


def _checked_url(base_url: str) -> str:
    """A submitted base URL, or the 400 that says what is wrong with it."""
    if not base_url.startswith(("http://", "https://")):
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            i18n.t("The base URL must start with http:// or https://"),
        )
    if "{" in base_url or "}" in base_url:
        # A region's pattern, sent as it stood.
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            i18n.t(
                "Replace {WorkspaceId} in the base URL with your workspace's id: "
                "the provider's console shows the whole host."
            ),
        )
    return base_url


def form_context(db: DBSession) -> dict:
    """What the Add form reads: the types and what each one's form knows."""
    return {
        "provider_types": providers.TYPES,
        "provider_defaults": {t.id: t.default_base_url for t in providers.TYPES.values()},
        "billing_types": [t.id for t in providers.TYPES.values() if t.balance_needs_billing_key],
        "regions": _regions(),
        "key_rules": _key_rules(),
        "interactive_types": [t.id for t in providers.TYPES.values() if t.interactive_only],
        "currencies": tuple(settings_store.CURRENCIES),
        "default_currency": settings_store.currency(db) or DEFAULT_CURRENCY,
    }


# Header names are a narrow set on purpose: a newline would let one field write
# a second header, and a colon in a name splits it. Anything outside it is
# dropped rather than repaired -- a header nobody can see the effect of is worse
# than one that is visibly missing.
_HEADER_NAME = re.compile(r"^[A-Za-z0-9!#$%&'*+.^_`|~-]{1,64}$")


def _parse_headers(raw: str) -> dict[str, str]:
    """`Name: value` per line, into the dict the client sends verbatim."""
    headers: dict[str, str] = {}
    for line in (raw or "").splitlines()[:20]:
        name, _, value = line.partition(":")
        name = name.strip()
        value = value.strip()[:500]
        if name and value and _HEADER_NAME.match(name):
            headers[name] = value
    return headers


def _type(raw: str, kind: str = "") -> str:
    """The submitted provider type, or -- from an older form that sends only a
    dialect -- the type that dialect means; the generic type for anything this
    release does not know."""
    wanted = (raw or "").strip().lower()
    if wanted in providers.TYPES:
        return wanted
    return providers.ANTHROPIC if (kind or "").strip().lower() == "anthropic" else (
        providers.OPENAI_COMPATIBLE
    )


def _currency(raw: str, fallback: str) -> str:
    code = (raw or "").strip().upper()
    return code if code in settings_store.CURRENCIES else fallback


def _provider(db: DBSession, raw: str, connection_id: str | None = None) -> str:
    """A submitted provider name, checked: the shape `PROVIDER_PATTERN` allows,
    and not another connection's. Lowercased first, so `DeepSeek` is accepted as
    the `deepseek` it means rather than refused for a capital."""
    provider = (raw or "").strip().lower()
    if not PROVIDER_PATTERN.match(provider):
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            i18n.t(
                "A provider name is 1 to 32 lowercase letters, digits and hyphens, "
                "and starts with a letter or a digit."
            ),
        )
    clash = db.scalar(
        select(Connection).where(
            Connection.provider == provider, Connection.id != (connection_id or "")
        )
    )
    if clash is not None:
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            i18n.t(
                "The connection “%(name)s” already uses the provider name “%(provider)s”.",
                name=clash.name,
                provider=provider,
            ),
        )
    return provider


@router.post("/connections")
async def create_connection(
    db: Db,
    user: AdminUser,
    name: str = Form(...),
    base_url: str = Form(""),
    api_key: str = Form(""),
    provider_type: str = Form(""),
    kind: str = Form(""),
    provider: str = Form(""),
    currency: str = Form(""),
    billing_key: str = Form(""),
    one_model_at_a_time: bool = Form(False),
    unload_url: str = Form(""),
    unload_method: str = Form(""),
    server: str = Form(""),
) -> Response:
    chosen_type = _type(provider_type, kind)
    base_url = _checked_url(
        base_url.strip().rstrip("/") or providers.get(chosen_type).default_base_url
    )
    # Required by the form; a scripted POST that leaves it out gets one made from
    # the name, as an older row does (`Connection`'s insert hook).
    chosen = _provider(db, provider) if provider.strip() else None

    position = db.scalar(select(func.coalesce(func.max(Connection.position), -1))) + 1
    connection = Connection(
        name=name.strip()[:120] or "Connection",
        base_url=base_url,
        api_key_encrypted=encrypt(api_key.strip()),
        billing_key_encrypted=encrypt(billing_key.strip()) if billing_key.strip() else "",
        position=position,
        provider_type=chosen_type,
        provider=chosen,
        currency=_currency(currency, settings_store.currency(db) or DEFAULT_CURRENCY),
        # What detection suggested, when the form carried it on (llama-swap).
        one_model_at_a_time=one_model_at_a_time,
        unload_url=unload_url.strip()[:500],
        unload_method="GET" if unload_method.strip().upper() == "GET" else "POST",
        # Which server detection found, so the capability probe and the
        # health check ask it the right questions.
        health_json={"server": server.strip()[:40]} if server.strip() else {},
    )
    db.add(connection)
    db.commit()

    # Discover models immediately: a connection that lists nothing is
    # indistinguishable from a broken one, and finding out now is the point.
    await refresh(db, connection)
    return RedirectResponse(
        f"/admin/connections/{connection.id}", status_code=status.HTTP_303_SEE_OTHER
    )


@router.post("/connections/detect")
async def detect_connection(
    request: Request, user: AdminUser, base_url: str = Form(""), api_key: str = Form("")
) -> Response:
    """What a pasted URL is: its provider type, and for a local server which
    one it is and what follows from that. Asks only the pasted address (see
    `services/llm/detect.py`); answers JSON for the form to fill itself from."""
    from fastapi.responses import JSONResponse

    found = await detect_service.detect(base_url, api_key.strip())
    if found.get("ok"):
        found["label"] = i18n.t(providers.get(found["provider_type"]).label)
    else:
        found["error"] = i18n.t(found.get("error") or "")
    return JSONResponse(found)


@router.post("/connections/{connection_id}")
async def update_connection(
    request: Request,
    db: Db,
    user: AdminUser,
    connection_id: str,
    name: str = Form(...),
    base_url: str = Form(...),
    api_key: str = Form(""),
    enabled: bool = Form(False),
    unload_url: str = Form(""),
    unload_method: str = Form("POST"),
    extra_headers: str = Form(""),
    data_group_id: str = Form(""),
    one_model_at_a_time: bool = Form(False),
    kind: str = Form(""),
    provider: str = Form(""),
    provider_type: str = Form(""),
    currency: str = Form(""),
    billing_key: str = Form(""),
) -> Response:
    connection = _connection(db, connection_id)
    # Empty is "not submitted" -- a page from an older release -- and leaves
    # each alone, as `data_group_id` below does.
    if provider.strip():
        connection.provider = _provider(db, provider, connection.id)
    if provider_type.strip() or kind.strip():
        connection.provider_type = _type(provider_type, kind)
    if currency.strip():
        connection.currency = _currency(currency, connection.currency or DEFAULT_CURRENCY)
    # The billing key as the API key is kept: the dots keep it, an emptied
    # field removes it, anything else replaces it.
    billing = billing_key.strip()
    if billing and billing != UNCHANGED_SENTINEL:
        connection.billing_key_encrypted = encrypt(billing)
    elif not billing:
        connection.billing_key_encrypted = ""
    connection.one_model_at_a_time = one_model_at_a_time
    # Which of the instance's data groups this provider reads. Empty is "not
    # submitted" -- an older page -- and leaves it alone; a personal group is
    # somebody else's arrangement and cannot be chosen here.
    chosen = data_group_id.strip()
    if chosen:
        group = data_groups.get(db, chosen)
        if group is not None and group.owner_id is None:
            connection.data_group_id = group.id
    connection.name = name.strip()[:120] or connection.name
    connection.base_url = _checked_url(base_url.strip().rstrip("/"))
    connection.enabled = enabled
    # How to ask this endpoint to drop its model, for image generation's
    # Preserve VRAM. Empty means it cannot be unloaded, which is the honest
    # answer for anything not running on the machine ComfyUI is on.
    connection.unload_url = unload_url.strip()[:500]
    method = unload_method.strip().upper()
    connection.unload_method = method if method in ("GET", "POST") else "POST"

    # `extra_headers_json` has been sent with every request to this endpoint
    # since it was added and written by no form in the application, so its one
    # documented use -- OpenRouter wants an `HTTP-Referer` and an `X-Title` --
    # was unreachable. One `Name: value` per line, because a JSON textarea asks
    # somebody to get braces right in a settings screen.
    connection.extra_headers_json = _parse_headers(extra_headers)

    submitted = api_key.strip()
    if submitted and submitted != UNCHANGED_SENTINEL:
        connection.api_key_encrypted = encrypt(submitted)
    elif not submitted:
        # An explicitly emptied field means "this endpoint needs no key".
        connection.api_key_encrypted = ""

    # Its media: only when the form carried that part (a page from an older
    # release does not, and leaves it alone). Rows are parallel lists; a row
    # with no model id is no row, which is also how one is removed.
    form = await request.form()
    if form.get("media_form"):
        models = [str(v) for v in form.getlist("media_model")]
        kinds = [str(v) for v in form.getlist("media_capability")]
        voices = [str(v) for v in form.getlist("media_voice")]
        prices = [str(v) for v in form.getlist("media_price")]
        ticked = {str(v) for v in form.getlist("media_enabled")}

        def at(values: list[str], index: int) -> str:
            return values[index] if index < len(values) else ""

        connection.media_json = media_store.normalise(
            {
                "prefer_audio": bool(form.get("media_prefer_audio")),
                "prefer_image": bool(form.get("media_prefer_image")),
                "models": [
                    {
                        "capability": at(kinds, index),
                        "model": model,
                        "voice": at(voices, index),
                        "price": at(prices, index),
                        "enabled": str(index) in ticked,
                    }
                    for index, model in enumerate(models)
                    if model.strip()
                ],
            }
        )

    # What the type keeps of its own (a ComfyUI's timeout and Preserve VRAM),
    # only when the form carried that part.
    if form.get("options_form") and not providers.serves_chat(connection.provider_type):
        connection.options_json = {
            **(connection.options_json or {}),
            "timeout": str(form.get("option_timeout") or ""),
            "preserve_vram": bool(form.get("option_preserve_vram")),
        }

    db.commit()
    saved = quote(i18n.t("Saved."))
    return RedirectResponse(
        f"/admin/connections/{connection.id}?saved={saved}", status_code=status.HTTP_303_SEE_OTHER
    )


@router.post("/connections/{connection_id}/test")
async def test_connection(
    request: Request, db: Db, user: AdminUser, connection_id: str
) -> Response:
    """Contact the endpoint, refresh what it offers, and record its health.
    Answers the connection's status card, which the page swaps in place."""
    connection = _connection(db, connection_id)
    message, error = await refresh(db, connection)
    return render(
        request,
        "admin/_connection_status.html",
        {
            "connection": connection,
            "row": _row_context(db, connection),
            "message": message,
            "message_kind": "error" if error else "success",
        },
    )


@router.post("/connections/{connection_id}/balance")
async def connection_balance(
    request: Request, db: Db, user: AdminUser, connection_id: str
) -> Response:
    """Read what the provider says is left (or was spent), keep it on the row,
    and draw the row again. Never on a reply's path."""
    connection = _connection(db, connection_id)
    found = await balance_service.read(
        Endpoint.from_connection(connection), decrypt(connection.billing_key_encrypted or "")
    )
    connection.health_json = {**(connection.health_json or {}), "balance": found}
    db.commit()
    return render(
        request,
        "admin/_connection_status.html",
        {
            "connection": connection,
            "row": _row_context(db, connection),
            "message": (
                i18n.t("%(name)s: balance read.", name=connection.name)
                if found.get("ok")
                else f"{connection.name}: {i18n.t(found.get('error') or '')}"
            ),
            "message_kind": "success" if found.get("ok") else "error",
        },
    )


async def refresh(db: DBSession, connection: Connection) -> tuple[str, bool]:
    """Ask a connection what it has, as its type is asked, and keep the
    answer. Returns what to say and whether that is an error.

    A provider of chat models lists them (`_refresh_models`) and has its
    health checked. A ComfyUI is asked for its checkpoints, samplers and
    schedulers (`_refresh_comfyui`). A speech server has no list to give: its
    models are typed, and each is tried on its own page."""
    type_id = providers.get(connection.provider_type).id
    if type_id == providers.COMFYUI:
        return await _refresh_comfyui(db, connection)
    if type_id == providers.SPEECH:
        from lembas.services.media import probe

        return await probe.speech_server(db, connection)
    count, error = await _refresh_models(db, connection)
    await health_service.check(db, connection)
    if error:
        return f"{connection.name}: {error}", True
    if count == 1:
        return i18n.t("%(name)s: found 1 model.", name=connection.name), False
    return i18n.t("%(name)s: found %(count)s models.", name=connection.name, count=count), False


async def _refresh_comfyui(db: DBSession, connection: Connection) -> tuple[str, bool]:
    """What this ComfyUI has: its samplers and schedulers are kept as found;
    a checkpoint not listed yet is added -- switched on when the connection
    had none (a new one draws at once), off otherwise, so a list somebody
    narrowed on purpose stays narrow. Nothing typed is ever removed."""
    from lembas.services.images import comfy

    config = comfy.Config(
        base_url=connection.base_url, api_key=decrypt(connection.api_key_encrypted), timeout=30.0
    )
    now = datetime.now(UTC)
    try:
        checkpoints, samplers, schedulers = await comfy.discover(config)
    except LLMError as exc:
        connection.last_error = exc.for_admins()
        connection.last_checked_at = now
        connection.health_json = {
            **(connection.health_json or {}), "status": "down", "error": exc.for_admins(),
            "checked_at": now.isoformat(),
        }
        db.commit()
        return f"{connection.name}: {exc.message}", True
    connection.options_json = {
        **(connection.options_json or {}), "samplers": samplers, "schedulers": schedulers
    }
    have = {entry.model for entry in media_store.entries(connection, media_store.CAP_IMAGE)}
    media = media_store.of(connection)
    first = not have
    media["models"] = media["models"] + [
        {"capability": media_store.CAP_IMAGE, "model": name, "enabled": first}
        for name in checkpoints
        if name not in have
    ]
    connection.media_json = media_store.normalise(media)
    connection.last_error = ""
    connection.last_checked_at = now
    connection.health_json = {
        **(connection.health_json or {}), "status": "ok", "error": "",
        "checked_at": now.isoformat(), "server": "comfyui",
    }
    db.commit()
    counts = {"checkpoints": len(checkpoints), "samplers": len(samplers),
              "schedulers": len(schedulers)}
    found = (
        i18n.t("Found 1 checkpoint, %(samplers)s samplers and %(schedulers)s schedulers.",
               **counts)
        if len(checkpoints) == 1
        else i18n.t(
            "Found %(checkpoints)s checkpoints, %(samplers)s samplers and "
            "%(schedulers)s schedulers.",
            **counts,
        )
    )
    return f"{connection.name}: {found}", False


async def _refresh_models(db: DBSession, connection: Connection) -> tuple[int, str]:
    """Sync the cached model list. Returns (count, error message)."""
    endpoint = Endpoint.from_connection(connection)
    try:
        discovered = await list_models(endpoint)
    except LLMError as exc:
        connection.last_error = exc.for_admins()
        connection.last_checked_at = datetime.now(UTC)
        db.commit()
        return 0, exc.for_admins()

    existing = {model.model_id: model for model in connection.models}
    seen: set[str] = set()

    # New models land after everything already ordered, rather than all at
    # position 0 where they would sort by id and shuffle the existing list.
    # No `or -1` after the coalesce: position 0 is falsy, so that idiom sent the
    # second discovered model back to 0 on top of the first.
    highest = db.scalar(select(func.coalesce(func.max(Model.position), -1)))
    next_position = int(highest if highest is not None else -1) + 1

    # What the provider says each model can do, where it says (`detect.py`):
    # recorded as detected, under whatever an administrator set by hand.
    server = str((connection.health_json or {}).get("server", ""))
    found = await detect_service.model_capabilities(endpoint, discovered, server)

    for entry in discovered:
        model_id = str(entry["id"])[:300]
        seen.add(model_id)
        if model_id in existing:
            # A context length is filled in only when nobody has one yet. A
            # refresh must never overwrite a number an administrator typed --
            # they are usually correcting the endpoint (and since detection,
            # what they typed is an override, which wins anyway).
            model = existing[model_id]
            if not model.context_length:
                model.context_length = context_from(entry)
            _record_output(model, entry)
            if model_id in found:
                capabilities_service.record_detected(model, *found[model_id])
            continue
        model = Model(
            connection_id=connection.id,
            model_id=model_id,
            position=next_position,
            context_length=context_from(entry),
            display_name=str(entry.get("display_name") or "")[:300],
            # An id that says "embed" is an embedding model; anything
            # else is a chat model until the model page says otherwise.
            kind=guess_kind(model_id),
        )
        _record_output(model, entry)
        if model_id in found:
            capabilities_service.record_detected(model, *found[model_id])
        db.add(model)
        next_position += 1

    # Models that vanished upstream are dropped, so the picker never offers
    # something the endpoint will reject.
    for model_id, model in existing.items():
        if model_id not in seen:
            db.delete(model)

    connection.last_error = ""
    connection.last_checked_at = datetime.now(UTC)
    db.commit()
    log.info("connection %s: %d models", connection.name, len(seen))
    return len(seen), ""


def _record_output(model: Model, entry: dict) -> None:
    """A model's output ceiling, where the endpoint states one (Anthropic's
    `max_tokens`, passed on as `max_output`), as `Model.output_limit`: a cap on
    what a request may ask for, never what it asks for by default."""
    output = entry.get("max_output")
    if isinstance(output, int) and not isinstance(output, bool) and output > 0:
        model.output_limit = output


@router.post("/connections/{connection_id}/delete")
async def delete_connection(db: Db, user: AdminUser, connection_id: str) -> Response:
    connection = _connection(db, connection_id)
    # Its models may be the instance's default source for speech or pictures
    # (`services/media/sources.py`). The choice is kept, not cleared -- the
    # endpoint is never quietly used in its place -- and the administrator
    # is told where to choose again.
    from lembas.services.media import sources as media_sources

    was_default = media_sources.defaults_naming(db, connection.id)
    name = connection.name
    # A ComfyUI's workflows are somebody's work: they stay, for every ComfyUI.
    from sqlalchemy import update

    from lembas.db.models import ImageWorkflow

    db.execute(
        update(ImageWorkflow)
        .where(ImageWorkflow.connection_id == connection.id)
        .values(connection_id=None)
    )
    db.delete(connection)
    db.commit()
    target = "/admin/connections"
    if was_default:
        target += "?message=" + quote(
            i18n.t(
                "%(name)s was a default under Media. "
                "Choose another there: until then nothing is served by default.",
                name=name,
            )
        )
    return RedirectResponse(target, status_code=status.HTTP_303_SEE_OTHER)
