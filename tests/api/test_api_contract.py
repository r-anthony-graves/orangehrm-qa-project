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


def _while_total_is_steady(api, read):
    """Return the employee total and ``read()``, taken while nobody added or removed an employee.

    Other tests, or other visitors to the public demo, change the total at any time. That isn't a defect, so the
    reads are repeated until the total is the same before and after them.
    """
    def total() -> int:
        return get_json(api, "pim/employees", limit=1)["meta"]["total"]

    for _ in range(10):
        before = total()
        result = read()
        if total() == before:
            return before, result
    pytest.fail("the number of employees changed during all 10 attempts")


def test_pagination_pages_do_not_overlap_and_total_is_stable(api_admin):
    """TC-API-006: limit/offset return disjoint pages, and `total` does not change between pages."""
    # Sorted by a unique key. The default sort, by last name, has no tie-breaker, so two employees with the same
    # last name can swap places between two queries, and one of them then shows on both pages. New employees get
    # higher numbers, so they land at the end and cannot shift these pages either.
    total, (first, second) = _while_total_is_steady(api_admin, lambda: [
        get_json(api_admin, "pim/employees", limit=2, offset=offset, sortField="employee.empNumber", sortOrder="ASC")
        for offset in (0, 2)])
    if total < 3:
        pytest.skip("need at least 3 employees to compare two pages")

    assert len(first["data"]) == 2
    assert 1 <= len(second["data"]) <= 2
    assert {e["empNumber"] for e in first["data"]}.isdisjoint({e["empNumber"] for e in second["data"]})
    assert first["meta"]["total"] == second["meta"]["total"] == total


def test_employee_count_matches_list_total(api_admin):
    """TC-API-007: /count and the list's meta.total agree (two code paths, one source of truth)."""
    total, count = _while_total_is_steady(
        api_admin, lambda: get_json(api_admin, "pim/employees/count")["data"]["count"])

    assert count == total


def test_name_filter_returns_only_matching_employees(api_admin):
    """TC-API-008: `nameOrId` narrows the list, still includes the target, and excludes non-matches."""
    # The oldest record on the page: the newest may belong to another test that is about to delete it.
    target = min(get_json(api_admin, "pim/employees", limit=50)["data"], key=lambda e: e["empNumber"])
    term = target["lastName"]

    results = get_json(api_admin, "pim/employees", nameOrId=term, limit=50)["data"]

    assert target["empNumber"] in {e["empNumber"] for e in results}
    for employee in results:
        haystack = " ".join(str(employee.get(k) or "") for k in ("firstName", "middleName", "lastName", "employeeId"))
        assert term.lower() in haystack.lower(), f"{employee} does not match filter '{term}'"
