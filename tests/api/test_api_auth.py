"""API authentication checks. Read-only: safe against any OrangeHRM instance, incl. the public demo."""

import pytest

from utils.api_client import API, ApiLoginError, open_session

PROTECTED_ENDPOINTS = [
    "pim/employees",
    "pim/employees/count",
    "admin/job-titles",
    "admin/users",
    "leave/leave-types",
]


@pytest.mark.parametrize("path", PROTECTED_ENDPOINTS)
def test_anonymous_request_is_rejected(api_anon, path):
    """REQ-11.1 / TC-API-001: an API call without a session must not return data."""
    resp = api_anon.get(f"{API}/{path}")

    assert resp.status == 401, f"expected 401 for anonymous GET {path}, got {resp.status}"
    body = resp.json()
    # The error must be a JSON envelope, and must not leak any record data.
    assert body["error"]["status"] == 401
    assert "data" not in body


def test_invalid_credentials_do_not_create_a_session(playwright, base_url, mock_data):
    """TC-API-002: wrong credentials are refused instead of yielding an authenticated session."""
    bad = mock_data["users"]["invalid_login"]

    with pytest.raises(ApiLoginError):
        open_session(playwright, base_url, bad["username"], bad["password"])


def test_valid_admin_session_can_read(api_admin):
    """TC-API-003: the same endpoint that rejected anonymous callers works once authenticated."""
    resp = api_admin.get(f"{API}/pim/employees", params={"limit": 1})

    assert resp.status == 200
    assert resp.json()["meta"]["total"] >= 1
