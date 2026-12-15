"""Create / read / update / delete lifecycles. Local instance only; every test cleans up after itself."""

from utils.api_client import API, expect_status, get_json, invalid_param_keys


def _count(api_admin) -> int:
    return get_json(api_admin, "pim/employees/count")["data"]["count"]


def test_employee_full_lifecycle(api_admin, cleanup, unique_suffix):
    """TC-API-013: create -> read -> update -> duplicate-id rejected -> delete -> gone, count restored."""
    start = _count(api_admin)
    employee_id = f"API{unique_suffix}"  # <= 10 chars, unique per run

    # Create
    created = expect_status(api_admin.post(f"{API}/pim/employees", data={
        "firstName": "Api", "lastName": "Lifecycle", "employeeId": employee_id}), 200).json()["data"]
    emp_number = created["empNumber"]
    cleanup["pim/employees"].append(emp_number)
    assert created["employeeId"] == employee_id
    assert _count(api_admin) == start + 1

    # Read
    read = get_json(api_admin, f"pim/employees/{emp_number}/personal-details")["data"]
    assert (read["firstName"], read["lastName"], read["employeeId"]) == ("Api", "Lifecycle", employee_id)

    # Update, then read the change back (a 200 alone does not prove it was persisted)
    expect_status(api_admin.put(f"{API}/pim/employees/{emp_number}/personal-details", data={
        "firstName": "Api", "lastName": "Renamed", "employeeId": employee_id}), 200)
    assert get_json(api_admin, f"pim/employees/{emp_number}/personal-details")["data"]["lastName"] == "Renamed"

    # Business rule: employee ids are unique
    duplicate = api_admin.post(f"{API}/pim/employees", data={
        "firstName": "Api", "lastName": "Duplicate", "employeeId": employee_id})
    assert duplicate.status == 422
    assert invalid_param_keys(duplicate) == {"employeeId"}
    assert _count(api_admin) == start + 1, "the rejected duplicate must not create a record"

    # Delete, then prove it is gone
    deleted = expect_status(api_admin.fetch(f"{API}/pim/employees", method="DELETE",
                                            data={"ids": [emp_number]}), 200).json()
    assert deleted["data"] == [emp_number]
    assert api_admin.get(f"{API}/pim/employees/{emp_number}/personal-details").status != 200
    assert _count(api_admin) == start


def test_deleting_a_nonexistent_employee_is_a_404(api_admin, local_only):
    """TC-API-014: deleting an id that does not exist reports 'not found' instead of silently succeeding."""
    resp = api_admin.fetch(f"{API}/pim/employees", method="DELETE", data={"ids": [999999]})

    assert resp.status == 404


def test_job_title_lifecycle_and_uniqueness(api_admin, cleanup, unique_suffix):
    """TC-API-015: job titles can be created, renamed and deleted, and names must be unique."""
    title = f"API Title {unique_suffix}"

    created = expect_status(api_admin.post(f"{API}/admin/job-titles", data={"title": title}), 200).json()["data"]
    title_id = created["id"]
    cleanup["admin/job-titles"].append(title_id)
    assert created["title"] == title

    duplicate = api_admin.post(f"{API}/admin/job-titles", data={"title": title})
    assert duplicate.status == 422
    assert "title" in invalid_param_keys(duplicate)

    renamed = f"{title} v2"
    expect_status(api_admin.put(f"{API}/admin/job-titles/{title_id}", data={
        "title": renamed, "description": "", "note": ""}), 200)
    assert get_json(api_admin, f"admin/job-titles/{title_id}")["data"]["title"] == renamed

    expect_status(api_admin.fetch(f"{API}/admin/job-titles", method="DELETE", data={"ids": [title_id]}), 200)
    titles = get_json(api_admin, "admin/job-titles", limit=500)["data"]
    assert title_id not in {t["id"] for t in titles}
