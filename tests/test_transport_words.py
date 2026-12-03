"""A provider that answered with a body nobody could decode was reached.

`httpx.DecodingError` is a `RequestError`, and every `except RequestError`
that says "could not reach" was saying it about a server that had answered --
sending somebody to check a network that is fine.
"""

from __future__ import annotations

import asyncio

import httpx
import pytest

from lembas.services import fetch, transport

UNREAD = httpx.DecodingError("Error -3 while decompressing data: incorrect header check")


def test_an_undecodable_answer_is_not_called_unreachable():
    words = transport.said(UNREAD, "search.example.org")
    assert "answered, but its answer could not be read" in words
    assert "reach" not in words.lower()
    # About a thing with an article, the sentence still starts with a capital.
    assert transport.said(UNREAD, "the weather tool").startswith("The weather tool answered")


def test_a_refused_connection_still_is():
    refused = httpx.ConnectError("All connection attempts failed")
    assert transport.said(refused, "search.example.org").startswith(
        "Could not reach search.example.org"
    )
    assert transport.said(refused, "x", unreached="Its own words.") == "Its own words."


def test_a_relayed_completion_says_which():
    from lembas.api.v1 import openai as v1

    assert "could not be read" in v1._unreached(UNREAD)
    assert "could not be reached" in v1._unreached(httpx.ConnectError("refused"))


def test_a_fetched_page_that_does_not_decode_says_so(monkeypatch):
    """Through `fetch` itself: a body that claims gzip and is not."""

    def garbage(request: httpx.Request) -> httpx.Response:
        return httpx.Response(
            200,
            headers={"content-encoding": "gzip", "content-type": "text/html"},
            content=b"this is not gzip",
        )

    real = httpx.AsyncClient

    def client(*args, **kwargs):
        kwargs["transport"] = httpx.MockTransport(garbage)
        return real(*args, **kwargs)

    monkeypatch.setattr(fetch.httpx, "AsyncClient", client)
    monkeypatch.setattr(fetch, "check_address", lambda url, **kwargs: url)

    async def public(host, port):
        return ["93.184.216.34"]

    monkeypatch.setattr(fetch, "resolve", public)
    with pytest.raises(fetch.FetchError) as caught:
        asyncio.run(fetch.fetch("http://pages.example.org/"))
    assert "could not be read" in caught.value.message
    assert "Could not reach" not in caught.value.message
