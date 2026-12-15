"""Response-contract checks for list endpoints. Read-only: safe against any OrangeHRM instance."""

import pytest

from utils.api_client import API, get_json

LIST_ENDPOINTS = [
    "pim/employees",
    "admin/job-titles",
    "admin/employment-statuses",
    "admin/nationalities",
    "admin/locations",
    "admin/job-categories",
]
EMPLOYEE_FIELDS = {"empNumber", "firstName", "lastName", "employeeId"}


@pytest.mark.parametrize("path", LIST_ENDPOINTS)
def test_list_endpoint_follows_the_response_envelope(api_admin, path):
    """TC-API-004: every list endpoint returns {data: [...], meta: {total}, rels} as JSON."""
    resp = api_admin.get(f"{API}/{path}", params={"limit": 5})

    assert resp.status == 200
    assert "application/json" in resp.headers["content-type"]
    body = resp.json()
    assert set(body) >= {"data", "meta", "rels"}
    assert isinstance(body["data"], list)
    assert isinstance(body["meta"]["total"], int)
    assert body["meta"]["total"] >= len(body["data"]), "total must never be smaller than the page returned"


def test_employee_records_expose_the_documented_fields(api_admin):
    """TC-API-005: each employee in the list carries the identifying fields clients rely on."""
    body = get_json(api_admin, "pim/employees", limit=5)

    assert body["data"], "the target instance should have at least one employee"
    for employee in body["data"]:
        assert EMPLOYEE_FIELDS <= set(employee), f"missing {EMPLOYEE_FIELDS - set(employee)}"
        assert isinstance(employee["empNumber"], int)


def test_pagination_pages_do_not_overlap_and_total_is_stable(api_admin):
    """TC-API-006: limit/offset return disjoint pages, and `total` does not change between pages."""
    first = get_json(api_admin, "pim/employees", limit=2, offset=0)
    if first["meta"]["total"] < 3:
        pytest.skip("need at least 3 employees to compare two pages")
    second = get_json(api_admin, "pim/employees", limit=2, offset=2)

    assert len(first["data"]) == 2
    assert 1 <= len(second["data"]) <= 2
    assert {e["empNumber"] for e in first["data"]}.isdisjoint({e["empNumber"] for e in second["data"]})
    assert first["meta"]["total"] == second["meta"]["total"]


def test_employee_count_matches_list_total(api_admin):
    """TC-API-007: /count and the list's meta.total agree (two code paths, one source of truth)."""
    total = get_json(api_admin, "pim/employees", limit=1)["meta"]["total"]
    count = get_json(api_admin, "pim/employees/count")["data"]["count"]

    assert count == total


def test_name_filter_returns_only_matching_employees(api_admin):
    """TC-API-008: `nameOrId` narrows the list, still includes the target, and excludes non-matches."""
    target = get_json(api_admin, "pim/employees", limit=1)["data"][0]
    term = target["lastName"]

    results = get_json(api_admin, "pim/employees", nameOrId=term, limit=50)["data"]

    assert target["empNumber"] in {e["empNumber"] for e in results}
    for employee in results:
        haystack = " ".join(str(employee.get(k) or "") for k in ("firstName", "middleName", "lastName", "employeeId"))
        assert term.lower() in haystack.lower(), f"{employee} does not match filter '{term}'"
