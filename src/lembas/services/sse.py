"""Server-sent event framing.

Small, but worth isolating: getting the wire format subtly wrong is the usual
cause of a stream that "works" until a model emits a newline.
"""

from __future__ import annotations

# Sent into a silent stream, so proxies that kill idle connections (nginx
# defaults to 60s) do not drop it while a model is still thinking -- and so a
# client can read silence as a dead connection: every long-lived stream says
# something at least every `KEEPALIVE_WITHIN` seconds, and a client that has
# heard nothing for three times that opens the stream again.
KEEPALIVE = ": keepalive\n\n"
KEEPALIVE_WITHIN = 15.0
# The silence after which a stream sends the comment. Below the promise by more
# than the slowest stream's polling step (two seconds), so that the frame is on
# the wire inside the fifteen seconds, not decided at the fifteenth.
KEEPALIVE_AFTER = 12.0


def event(name: str, data: str) -> str:
    """Frame one SSE event.

    A payload containing newlines must be split across several `data:` lines;
    the browser rejoins them with "\\n". Sending a raw newline inside a single
    data line silently truncates the event, which is exactly what happens the
    first time a model emits a code block.
    """
    lines = data.split("\n")
    body = "".join(f"data: {line}\n" for line in lines)
    return f"event: {name}\n{body}\n"
