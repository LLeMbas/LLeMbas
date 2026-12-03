"""A failing connection is named to whoever was using it, and its address
is kept for administrators (`services/llm/openai_client.py`).

The address can be an internal host, or carry a key in its user part; a
person who only chats has no business with either."""

from __future__ import annotations

import httpx
import pytest

from lembas.services.llm import openai_client
from lembas.services.llm.openai_client import Endpoint, masked_address, wrap_transport_error

URL = "https://user:s3cret@models.internal.test:8443/v1?key=abc"


def _endpoint(name="Workshop GPU"):
    return Endpoint(base_url=URL, api_key="", extra_headers={}, name=name)


@pytest.mark.parametrize("exc", [
    httpx.ConnectError("refused"),
    httpx.ReadTimeout("slow"),
    httpx.RemoteProtocolError("odd"),
    httpx.DecodingError("garbled"),
])
def test_a_person_is_told_the_connections_name_not_its_address(exc):
    error = wrap_transport_error(exc, _endpoint())
    assert "Workshop GPU" in error.message
    for secret in ("models.internal.test", "s3cret", "user", "8443", "key=abc"):
        assert secret not in error.message


def test_an_unnamed_connection_is_the_connection():
    error = wrap_transport_error(httpx.ConnectError("refused"), _endpoint(name=""))
    assert "the connection" in error.message and "internal" not in error.message


def test_an_administrator_gets_the_address_without_its_credentials():
    error = wrap_transport_error(httpx.ConnectError("refused"), _endpoint())
    shown = error.for_admins()
    assert "https://***@models.internal.test:8443/v1" in shown
    assert "s3cret" not in shown and "user:" not in shown and "key=abc" not in shown


def test_masking_keeps_an_address_with_no_credentials_as_it_is():
    assert masked_address("http://[::1]:8080/v1") == "http://[::1]:8080/v1"
    assert masked_address("http://localhost/v1/") == "http://localhost/v1/"


def test_the_admin_pages_store_the_address_and_nothing_else_does():
    import inspect

    from lembas.api import admin

    source = inspect.getsource(admin)
    assert "connection.last_error = exc.for_admins()" in source
    assert "for_admins" not in inspect.getsource(openai_client.wrap_transport_error)
