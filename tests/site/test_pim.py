"""PIM: adding, finding and deleting employees, employee reports, data import and passwords."""

from __future__ import annotations

import pytest
from playwright.sync_api import expect

from pages.base_page import BasePage
from pages.login_page import LoginPage
from tests.site.conftest import Person, remove
from utils.api_client import get_json

pytestmark = [pytest.mark.e2e, pytest.mark.regression]


def _find(api, text: str) -> list[dict]:
    return get_json(api, "pim/employees", nameOrId=text)["data"]


def _delete_found(api, text: str) -> None:
    numbers = [e["empNumber"] for e in _find(api, text)]
    if numbers:
        remove(api, "pim/employees", *numbers)


def _use_own_id(form: BasePage, employee_id: str) -> None:
    """Replace the suggested id. Two forms open at once are offered the same one, and the second save is refused."""
    expect(form.field("Employee Id").locator("input")).not_to_have_value("")  # OrangeHRM did suggest one
    form.fill_text("Employee Id", employee_id)


def test_add_employee_through_the_form(logged_in_page, api_admin, undo, unique_suffix):
    """TC-PIM-003: the saved employee opens on their profile and is in the employee list."""
    first = f"Added{unique_suffix}"
    undo.append(lambda: _delete_found(api_admin, first))
    form = BasePage(logged_in_page).go("pim/addEmployee")
    logged_in_page.get_by_placeholder("First Name").fill(first)
    logged_in_page.get_by_placeholder("Last Name").fill("Tester")
    _use_own_id(form, unique_suffix)
    form.save()

    logged_in_page.wait_for_url("**/pim/viewPersonalDetails/empNumber/*")
    expect(logged_in_page.get_by_role("heading", name=f"{first} Tester")).to_be_visible()
    assert [e["lastName"] for e in _find(api_admin, first)] == ["Tester"]


@pytest.mark.admin_tasks
def test_add_employee_with_login_details(logged_in_page, api_admin, undo, sign_in, unique_suffix):
    first, password = f"Login{unique_suffix}", f"Temp-{unique_suffix}-Pw1!"
    undo.append(lambda: _delete_found(api_admin, first))
    form = BasePage(logged_in_page).go("pim/addEmployee")
    logged_in_page.get_by_placeholder("First Name").fill(first)
    logged_in_page.get_by_placeholder("Last Name").fill("Tester")
    _use_own_id(form, unique_suffix)
    logged_in_page.locator(".oxd-switch-input").click()
    form.fill_text("Username", f"login.{unique_suffix}")
    form.fill_text("Password", password)
    form.fill_text("Confirm Password", password)
    form.save()

    page = sign_in(Person(0, first, "Tester", f"login.{unique_suffix}", password))
    expect(page.locator(".oxd-userdropdown-name")).to_have_text(f"{first} Tester")


def test_add_employee_required_names(logged_in_page):
    form = BasePage(logged_in_page).go("pim/addEmployee")
    form.click_button("Save")
    expect(logged_in_page.get_by_text("Required", exact=True)).to_have_count(2)  # first and last name


def test_duplicate_employee_id_is_rejected(logged_in_page):
    form = BasePage(logged_in_page).go("pim/addEmployee")
    form.fill_text("Employee Id", "SEED0005")
    expect(form.field_error("Employee Id")).to_have_text("Employee Id already exists")


@pytest.mark.parametrize("by", ["name", "id", "job title", "supervisor"])
def test_employee_search_returns_only_matches(logged_in_page, api_admin, by):
    """TS-PIM-006 and TS-PIM-007: the list shows exactly the employees the API finds."""
    listing = BasePage(logged_in_page).go("pim/viewEmployeeList")
    if by == "name":
        listing.fill_text("Employee Name", "Aisha")
        expected = _find(api_admin, "Aisha")
    elif by == "id":
        listing.fill_text("Employee Id", "SEED0005")
        expected = get_json(api_admin, "pim/employees", employeeId="SEED0005")["data"]
    elif by == "job title":
        title = get_json(api_admin, "pim/employees", nameOrId="SEED0005", model="detailed")["data"][0]["jobTitle"]
        listing.select_option("Job Title", title["title"])
        expected = get_json(api_admin, "pim/employees", jobTitleId=title["id"])["data"]
    else:
        listing.pick_suggestion("Supervisor Name", "Grace")
        boss = _find(api_admin, "Grace")[0]["empNumber"]
        expected = get_json(api_admin, "pim/employees", **{"supervisorEmpNumbers[]": boss})["data"]
    listing.click_button("Search")

    assert expected, "the seed data has nobody to find"
    expect(listing.rows()).to_have_count(len(expected))
    for employee in expected:
        expect(listing.rows(employee["employeeId"])).to_have_count(1)


def test_employee_search_with_no_match(logged_in_page, unique_suffix):
    """TS-PIM-008."""
    listing = BasePage(logged_in_page).go("pim/viewEmployeeList")
    listing.fill_text("Employee Id", f"x{unique_suffix}")
    listing.click_button("Search")
    listing.verify_no_records()
    expect(listing.rows()).to_have_count(0)


def test_employee_can_be_deleted_from_the_list(logged_in_page, api_admin, hire):
    person = hire()
    listing = BasePage(logged_in_page).go("pim/viewEmployeeList")
    listing.fill_text("Employee Name", person.first)
    listing.click_button("Search")
    listing.click_row_icon(person.first, "bi-trash")
    listing.confirm_delete()
    assert _find(api_admin, person.first) == []


def test_several_employees_can_be_deleted_at_once(logged_in_page, api_admin, hire, unique_suffix):
    hire(), hire()
    listing = BasePage(logged_in_page).go("pim/viewEmployeeList")
    listing.fill_text("Employee Name", unique_suffix)
    listing.click_button("Search")
    expect(listing.rows()).to_have_count(2)
    for row in listing.rows().all():
        row.locator(".oxd-checkbox-input").click()
    listing.click_button("Delete Selected")
    listing.confirm_delete()
    assert _find(api_admin, unique_suffix) == []


@pytest.mark.employee
def test_employee_changes_their_password(sign_in, hire, page, unique_suffix):
    person, new = hire(login=True), f"Changed-{unique_suffix}-Pw2!"
    own = sign_in(person)
    form = BasePage(own).go("pim/updatePassword")
    form.fill_text("Current Password", person.password)
    form.fill_text("Password", new)
    form.fill_text("Confirm Password", new)
    form.save()

    login = LoginPage(page)
    login.open()
    login.login(person.username, person.password)
    login.verify_invalid_credentials_message()
    login.login(person.username, new)
    page.wait_for_url("**/dashboard/index")


@pytest.mark.employee
def test_change_password_needs_the_current_one(sign_in, hire, unique_suffix):
    person, new = hire(login=True), f"Changed-{unique_suffix}-Pw2!"
    form = BasePage(sign_in(person)).go("pim/updatePassword")
    form.fill_text("Current Password", "wrong-password")
    form.fill_text("Password", new)
    form.fill_text("Confirm Password", new)
    form.click_button("Save")
    expect(form.page.get_by_text("Current Password is Incorrect")).to_be_visible()
    sign_in(person)  # the old password still works


def test_employee_report_can_be_defined_run_and_deleted(logged_in_page, api_admin, undo, unique_suffix):
    name = f"E2e report {unique_suffix}"
    undo.append(lambda: [remove(api_admin, "pim/reports/defined", r["id"]) for r in
                         get_json(api_admin, "pim/reports/defined", limit=0)["data"] if r["name"] == name])
    form = BasePage(logged_in_page).go("pim/definePredefinedReport")
    form.fill_text("Report Name", name)
    form.select_option("Select Display Field Group", "Personal")
    form.select_option("Select Display Field", "Employee First Name")
    logged_in_page.locator("button:has(.bi-plus)").last.click()
    form.save()

    logged_in_page.wait_for_url("**/pim/displayPredefinedReport/*")
    expect(logged_in_page.get_by_text(name)).to_be_visible()
    # The report draws only the rows in view, so check an employee near the top of the seed data.
    expect(logged_in_page.get_by_text("Aisha", exact=True).first).to_be_visible()

    listing = BasePage(logged_in_page).go("pim/viewDefinedPredefinedReports")
    listing.click_row_icon(name, "bi-trash")
    listing.confirm_delete()
    expect(listing.rows(name)).to_have_count(0)


def test_employees_can_be_imported_from_csv(logged_in_page, api_admin, undo, tmp_path, unique_suffix):
    sample = api_admin.get("/web/index.php/pim/sampleCsvDownload").text().splitlines()[0]
    first = f"Csv{unique_suffix}"
    undo.append(lambda: _delete_found(api_admin, first))
    columns = sample.split(",")
    row = [first if "first" in c.lower() else "Imported" if "last" in c.lower() else "" for c in columns]
    file = tmp_path / "people.csv"
    file.write_text(sample + "\n" + ",".join(row) + "\n", encoding="utf-8")
    BasePage(logged_in_page).go("pim/pimCsvImport")
    logged_in_page.locator("input[type=file]").set_input_files(file)
    logged_in_page.get_by_role("button", name="Upload").click()

    expect(logged_in_page.get_by_text("1 Record Successfully Imported")).to_be_visible()
    assert [e["lastName"] for e in _find(api_admin, first)] == ["Imported"]


def test_import_rejects_other_file_types(logged_in_page, tmp_path):
    file = tmp_path / "people.txt"
    file.write_text("not a csv", encoding="utf-8")
    BasePage(logged_in_page).go("pim/pimCsvImport")
    logged_in_page.locator("input[type=file]").set_input_files(file)
    expect(logged_in_page.get_by_text("File type not allowed")).to_be_visible()
