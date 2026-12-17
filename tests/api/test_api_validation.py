"""Input-validation checks.

GET-parameter validation is read-only and runs everywhere. Request-body validation uses POST
(which would create data if validation were missing), so it is limited to a local instance, and
each test also proves that nothing was created by the rejected request.
"""

import pytest

from utils.api_client import API, expect_status, get_json, invalid_param_keys

BAD_QUERY_PARAMS = [
    pytest.param("pim/employees", {"limit": "abc"}, {"limit"}, id="non-numeric-limit"),
    pytest.param("pim/employees", {"offset": "-1"}, {"offset"}, id="negative-offset"),
    pytest.param("pim/employees", {"sortField": "bogus"}, {"sortField"}, id="unknown-sort-field"),
]

# Name lengths (the limit is 30). The test fills them with a name of its own, so it can look for that name afterwards.
VALID, TOO_LONG = 10, 31

BAD_EMPLOYEE_BODIES = [
    pytest.param({}, {"firstName", "lastName"}, id="empty-body"),
    pytest.param({"firstName": VALID}, {"lastName"}, id="missing-last-name"),
    pytest.param({"lastName": VALID}, {"firstName"}, id="missing-first-name"),
    pytest.param({"firstName": TOO_LONG, "lastName": VALID}, {"firstName"}, id="first-name-too-long"),
    pytest.param({"firstName": VALID, "lastName": TOO_LONG}, {"lastName"}, id="last-name-too-long"),
]


@pytest.mark.parametrize(("path", "params", "expected_keys"), BAD_QUERY_PARAMS)
def test_invalid_query_parameters_are_rejected_with_the_offending_key(api_admin, path, params, expected_keys):
    """TC-API-009: bad query input gets a 422 that names exactly which parameter is wrong."""
    resp = api_admin.get(f"{API}/{path}", params=params or None)

    assert resp.status == 422, f"expected 422, got {resp.status}: {resp.text()[:200]}"
    assert invalid_param_keys(resp) == expected_keys


@pytest.mark.xfail(strict=True, reason="BUG-ORANGEHRM-001: nonexistent employee returns 422, spec says 404")
def test_nonexistent_employee_returns_404(api_admin):
    """TC-API-025: a well-formed id of a missing employee is 'Record Not Found', not a 422.

    Expected-failure test: it fails today (422), and will XPASS (a strict failure) as soon as the
    defect is fixed, which is the cue to remove the ``xfail`` marker.
    """
    resp = api_admin.get(f"{API}/pim/employees/999999/personal-details")

    assert resp.status == 404, f"expected 404, got {resp.status}: {resp.text()[:200]}"


def test_unknown_route_returns_404(api_admin):
    """TC-API-010: an unknown API path is a 404, not a 200 or a server error."""
    assert api_admin.get(f"{API}/pim/this-does-not-exist").status == 404


@pytest.mark.parametrize(("body", "expected_keys"), BAD_EMPLOYEE_BODIES)
def test_invalid_employee_body_is_rejected_and_creates_nothing(api_admin, local_only, unique_suffix, body, expected_keys):
    """TC-API-011: a rejected create names the bad fields and saves no employee.

    Looks for the employee itself, not a change in the total: other tests add employees at the same time.
    """
    name = f"Bad{unique_suffix}"

    resp = api_admin.post(f"{API}/pim/employees", data={field: name.ljust(size, "x") for field, size in body.items()})

    assert resp.status == 422, f"expected 422, got {resp.status}: {resp.text()[:200]}"
    assert invalid_param_keys(resp) == expected_keys
    created = [e for e in get_json(api_admin, "pim/employees", limit=0)["data"]
               if name in f"{e['firstName']} {e['lastName']}" or not (e["firstName"] and e["lastName"])]
    assert not created, f"a rejected request created data: {created}"


def test_weak_password_is_rejected_when_creating_a_user(api_admin, local_only):
    """TC-API-012: the password policy is enforced server-side, not only in the UI."""
    resp = api_admin.post(f"{API}/admin/users", data={
        "username": "api.weakpw", "password": "abc", "status": True, "userRoleId": 2, "empNumber": 1})

    assert resp.status == 422
    assert "password" in invalid_param_keys(resp)
    users = get_json(api_admin, "admin/users", limit=100)["data"]
    assert "api.weakpw" not in {u["userName"] for u in users}, "a user with a weak password was created"


@pytest.mark.xfail(strict=True, reason="BUG-ORANGEHRM-002: malformed JSON body is treated as empty and applied")
def test_malformed_json_body_is_rejected_and_changes_nothing(api_admin, local_only, cleanup):
    """TC-API-024: a body that is not valid JSON gets a 400 and must not overwrite existing data.

    Expected-failure test: today the PUT returns 200 and clears the employee's job details. It will
    XPASS (a strict failure) once the defect is fixed, which is the cue to remove the ``xfail``.
    """
    created = expect_status(api_admin.post(f"{API}/pim/employees", data={
        "firstName": "Api", "lastName": "Malformed"}), 200).json()
    emp_number = created["data"]["empNumber"]
    cleanup["pim/employees"].append(emp_number)
    job_url = f"{API}/pim/employees/{emp_number}/job-details"
    expect_status(api_admin.put(job_url, data={"joinedDate": "2023-01-09"}), 200)
    before = get_json(api_admin, f"pim/employees/{emp_number}/job-details")["data"]
    assert before["joinedDate"] == "2023-01-09", "test setup failed: job details were not saved"

    resp = api_admin.put(job_url, data='{"joinedDate": "2024-02-', headers={"content-type": "application/json"})

    assert resp.status == 400, f"expected 400, got {resp.status}: {resp.text()[:200]}"
    after = get_json(api_admin, f"pim/employees/{emp_number}/job-details")["data"]
    assert after == before, "a rejected malformed request changed the employee's job details"
