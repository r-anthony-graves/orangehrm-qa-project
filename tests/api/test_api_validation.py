"""Input-validation checks.

GET-parameter validation is read-only and runs everywhere. Request-body validation uses POST
(which would create data if validation were missing), so it is limited to a local instance, and
each test also proves that nothing was created by the rejected request.
"""

import pytest

from utils.api_client import API, get_json, invalid_param_keys

BAD_QUERY_PARAMS = [
    pytest.param("pim/employees", {"limit": "abc"}, {"limit"}, id="non-numeric-limit"),
    pytest.param("pim/employees", {"offset": "-1"}, {"offset"}, id="negative-offset"),
    pytest.param("pim/employees", {"sortField": "bogus"}, {"sortField"}, id="unknown-sort-field"),
    # Asserts CURRENT behaviour (422); the API spec says 404 -> BUG-ORANGEHRM-001
    pytest.param("pim/employees/999999/personal-details", {}, {"empNumber"}, id="nonexistent-employee"),
]

BAD_EMPLOYEE_BODIES = [
    pytest.param({}, {"firstName", "lastName"}, id="empty-body"),
    pytest.param({"firstName": "Api"}, {"lastName"}, id="missing-last-name"),
    pytest.param({"lastName": "Api"}, {"firstName"}, id="missing-first-name"),
    pytest.param({"firstName": "x" * 31, "lastName": "Api"}, {"firstName"}, id="first-name-too-long"),
    pytest.param({"firstName": "Api", "lastName": "x" * 31}, {"lastName"}, id="last-name-too-long"),
]


@pytest.mark.parametrize(("path", "params", "expected_keys"), BAD_QUERY_PARAMS)
def test_invalid_query_parameters_are_rejected_with_the_offending_key(api_admin, path, params, expected_keys):
    """TC-API-009: bad query input gets a 422 that names exactly which parameter is wrong."""
    resp = api_admin.get(f"{API}/{path}", params=params or None)

    assert resp.status == 422, f"expected 422, got {resp.status}: {resp.text()[:200]}"
    assert invalid_param_keys(resp) == expected_keys


def test_unknown_route_returns_404(api_admin):
    """TC-API-010: an unknown API path is a 404, not a 200 or a server error."""
    assert api_admin.get(f"{API}/pim/this-does-not-exist").status == 404


@pytest.mark.parametrize(("body", "expected_keys"), BAD_EMPLOYEE_BODIES)
def test_invalid_employee_body_is_rejected_and_creates_nothing(api_admin, local_only, body, expected_keys):
    """TC-API-011: a rejected create names the bad fields and leaves the employee count untouched."""
    before = get_json(api_admin, "pim/employees/count")["data"]["count"]

    resp = api_admin.post(f"{API}/pim/employees", data=body)

    assert resp.status == 422, f"expected 422, got {resp.status}: {resp.text()[:200]}"
    assert invalid_param_keys(resp) == expected_keys
    assert get_json(api_admin, "pim/employees/count")["data"]["count"] == before, "a rejected request created data"


def test_weak_password_is_rejected_when_creating_a_user(api_admin, local_only):
    """TC-API-012: the password policy is enforced server-side, not only in the UI."""
    resp = api_admin.post(f"{API}/admin/users", data={
        "username": "api.weakpw", "password": "abc", "status": True, "userRoleId": 2, "empNumber": 1})

    assert resp.status == 422
    assert "password" in invalid_param_keys(resp)
    users = get_json(api_admin, "admin/users", limit=100)["data"]
    assert "api.weakpw" not in {u["userName"] for u in users}, "a user with a weak password was created"
