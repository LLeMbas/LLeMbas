"""One check for every address a request asks to be sent back to
(`security/hardening.local_path`)."""

from __future__ import annotations

import pytest

from lembas.api.admin_models import local_back
from lembas.api.auth import _safe_next
from lembas.security.hardening import local_path


@pytest.mark.parametrize("raw", [
    "//evil.example/", "/\\evil.example", "/\\/evil.example", "https://evil.example/",
    "evil.example", "", None, "/ok\r\nSet-Cookie: x=1", "/tab\there", "javascript:alert(1)",
])
def test_anything_that_is_not_a_path_here_falls_back(raw):
    assert local_path(raw, "/home") == "/home"
    assert _safe_next(raw) == "/"


@pytest.mark.parametrize("raw", ["/", "/chat/abc?x=1#y", "/files/view?path=%2Fhome"])
def test_a_path_here_is_kept(raw):
    assert local_path(raw) == raw and _safe_next(raw) == raw


def test_the_admin_lists_keep_to_the_administration():
    assert local_back("/admin/models?page=2", "/admin/models") == "/admin/models?page=2"
    for raw in ("/settings", "/admin/\\evil.example", "//admin/x", "/admin/x\nY"):
        assert local_back(raw, "/admin/models") == "/admin/models"


def test_a_sign_in_does_not_send_anybody_elsewhere(client, registered):
    client.post("/auth/logout", follow_redirects=False)
    response = client.post(
        "/auth/login",
        data={"email": registered["email"], "password": registered["password"],
              "next": "/\\evil.example"},
        follow_redirects=False,
    )
    assert response.headers["location"] == "/"
