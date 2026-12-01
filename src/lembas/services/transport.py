"""What to say when a request to another server fails in transit.

`httpx.RequestError` covers two different things. Most of its kinds mean the
other side was not reached, or went away before it answered. One does not:
`httpx.DecodingError` is raised *after* an answer arrived, when its body could
not be decoded (a compressed body that does not decompress, say). Calling that
"could not reach" sends somebody to check a network that is fine -- and the
request may well have been carried out, so it is not one to repeat blindly.

`services/llm/openai_client.py:wrap_transport_error` makes the same split for
model endpoints (and marks what is safe to try again); this is the sentence
for everything else that calls out: a fetched page, a search provider, an MCP
server, a tool, a relayed completion.
"""

from __future__ import annotations

import httpx


def answered_unreadably(exc: Exception) -> bool:
    """The other side answered; what it sent could not be decoded."""
    return isinstance(exc, httpx.DecodingError)


def said(exc: Exception, who: str, *, unreached: str = "") -> str:
    """The sentence for `exc`, about `who` (a host, a name, "the X tool").

    `unreached`: the caller's own wording for the ordinary case, when it has
    one that does not start "Could not reach"."""
    if answered_unreadably(exc):
        return f"{who[:1].upper()}{who[1:]} answered, but its answer could not be read: {exc}"
    return unreached or f"Could not reach {who}: {exc}"


__all__ = ["answered_unreadably", "said"]
