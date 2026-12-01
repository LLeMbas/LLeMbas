"""What the `/v1` modules share."""

from __future__ import annotations

from fastapi.responses import JSONResponse

# What a 429 for "too many at once" says to wait: nothing here knows when one
# of the calls under way will end, so it is a short pause before asking again
# rather than a promise. A 429 for a rate carries the real number instead
# (`security/api_tokens.py`).
BUSY_RETRY_AFTER = 5


def error_response(
    status_code: int,
    message: str,
    kind: str = "invalid_request_error",
    *,
    retry_after: int | None = None,
) -> JSONResponse:
    """OpenAI's error shape, which every client already knows how to print.
    `retry_after`: seconds, sent as `Retry-After` -- every 429 says one."""
    return JSONResponse(
        {"error": {"message": message, "type": kind, "code": status_code}},
        status_code=status_code,
        headers={"Retry-After": str(max(1, int(retry_after)))} if retry_after else None,
    )
