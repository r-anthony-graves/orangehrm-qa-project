"""Time: timesheets, projects, time reports and attendance."""

from __future__ import annotations

from datetime import date

import pytest
from playwright.sync_api import Page, expect

from pages.base_page import BasePage
from tests.site.conftest import Person, remove
from utils.api_client import API, expect_status, get_json
from utils.settle import settle

pytestmark = [pytest.mark.e2e, pytest.mark.regression]


@pytest.fixture
def activity(api_admin, create, unique_suffix) -> tuple[str, str]:
    """A temporary project with one activity, as (project, activity)."""
    customer = create("time/customers", name=f"Cust {unique_suffix}")
    project = create("time/projects", name=f"Proj {unique_suffix}", customerId=customer["id"],
                     projectAdminsEmpNumbers=[])
    expect_status(api_admin.post(f"{API}/time/project/{project['id']}/activities",
                                 data={"name": "Testing"}), 200)
    return project["name"], "Testing"


def _fill_timesheet(page: Page, project: str, activity: str, hours: str = "8:00") -> BasePage:
    """Enter one day's work in this week's timesheet and save it."""
    sheet = BasePage(page).go("time/viewMyTimesheet")
    sheet.click_button("Edit")
    page.wait_for_url("**/time/editTimesheet/*")
    cells = page.locator("table input")
    cells.first.press_sequentially(project, delay=30)
    page.get_by_role("option").filter(has_text=project).first.click()
    page.locator("table .oxd-select-text").first.click()
    page.get_by_role("option", name=activity, exact=True).click()
    cells.nth(1).fill(hours)
    sheet.save()
    page.wait_for_url("**/time/viewMyTimesheet*")
    expect(page.get_by_text(project).first).to_be_visible()
    return sheet


def _open_submitted(page: Page, employee: Person) -> BasePage:
    sheet = BasePage(page).go("time/viewEmployeeTimesheet")
    sheet.rows(employee.first).get_by_role("button", name="View").click()
    expect(page.get_by_text("Status: Submitted")).to_be_visible()
    return sheet


@pytest.mark.parametrize("decision, status", [("Approve", "Approved"), ("Reject", "Rejected")])
@pytest.mark.supervisor
def test_supervisor_decides_on_a_timesheet(hire, worker, sign_in, activity, decision, status):
    boss = hire(login=True)
    employee = worker(supervisor=boss)
    own = sign_in(employee)
    _fill_timesheet(own, *activity).click_button("Submit")
    expect(own.get_by_text("Status: Submitted")).to_be_visible()

    _open_submitted(sign_in(boss), employee).click_button(decision)

    own.reload()

    settle(own)
    expect(own.get_by_text(f"Status: {status}")).to_be_visible()


@pytest.mark.employee
def test_timesheet_rejects_impossible_hours(hire, sign_in, activity):
    page = sign_in(hire(login=True))
    sheet = BasePage(page).go("time/viewMyTimesheet")
    sheet.click_button("Edit")
    page.wait_for_url("**/time/editTimesheet/*")
    page.locator("table input").nth(1).fill("25:00")
    expect(page.get_by_text("Should Be Less Than 24 and in HH:MM or Decimal Format")).to_be_visible()


def test_project_can_be_added_given_an_activity_and_deleted(logged_in_page, api_admin, create, undo, unique_suffix):
    name = f"Proj {unique_suffix}"
    customer = create("time/customers", name=f"Cust {unique_suffix}")["name"]
    undo.append(lambda: [remove(api_admin, "time/projects", p["id"])
                         for p in get_json(api_admin, "time/projects", name=name)["data"]])
    form = BasePage(logged_in_page).go("time/saveProject")
    form.fill_text("Name", name)
    form.pick_suggestion("Customer Name", customer)
    form.save()

    logged_in_page.wait_for_url("**/time/saveProject/*")
    logged_in_page.get_by_role("button", name="Add", exact=False).last.click()
    logged_in_page.get_by_role("dialog").locator("input").first.fill("Testing")
    logged_in_page.get_by_role("dialog").get_by_role("button", name="Save").click()
    expect(form.rows("Testing")).to_have_count(1)

    listing = BasePage(logged_in_page).go("time/viewProjects")
    listing.click_row_icon(name, "bi-trash")
    listing.confirm_delete()
    expect(listing.rows(name)).to_have_count(0)


def test_project_required_fields(logged_in_page):
    form = BasePage(logged_in_page).go("time/saveProject")
    form.click_button("Save")
    for label in ("Name", "Customer Name"):
        expect(form.field_error(label)).to_have_text("Required")


@pytest.mark.admin_tasks
def test_time_reports_include_logged_hours(worker, sign_in, activity, logged_in_page):
    """The employee and project reports both count the hours on the timesheet."""
    project, task = activity
    employee = worker()
    _fill_timesheet(sign_in(employee), project, task, "6:30")

    report = BasePage(logged_in_page).go("time/displayEmployeeReportCriteria")
    report.pick_suggestion("Employee Name", employee.first)
    report.click_button("View")
    expect(logged_in_page.get_by_text("Total Duration (Hours): 6.50")).to_be_visible()

    report.go("time/displayProjectReportCriteria")
    report.pick_suggestion("Project Name", project)
    report.click_button("View")
    expect(logged_in_page.get_by_text("Total Duration (Hours): 6.50")).to_be_visible()


def _punch_in(page: Page, note: str) -> None:
    form = BasePage(page).go("attendance/punchIn")
    page.locator("textarea").fill(note)
    page.get_by_role("button", name="In", exact=True).click()
    form.verify_toast("Successfully Saved")


@pytest.mark.employee
def test_punch_in_and_out_is_recorded(hire, sign_in, unique_suffix):
    page = sign_in(hire(login=True))
    _punch_in(page, f"in {unique_suffix}")
    page.wait_for_url("**/attendance/punchOut")
    page.locator("textarea").fill(f"out {unique_suffix}")
    page.get_by_role("button", name="Out", exact=True).click()
    page.wait_for_url("**/attendance/punchIn")

    records = BasePage(page).go("attendance/viewMyAttendanceRecord")
    expect(records.rows(f"in {unique_suffix}")).to_contain_text(f"out {unique_suffix}")


@pytest.mark.supervisor
def test_supervisor_sees_and_admin_deletes_an_attendance_record(hire, sign_in, logged_in_page, unique_suffix):
    boss = hire(login=True)
    employee = hire(login=True, supervisor=boss)
    _punch_in(sign_in(employee), f"in {unique_suffix}")

    for page, can_delete in ((sign_in(boss), False), (logged_in_page, True)):
        records = BasePage(page).go("attendance/viewAttendanceRecord")
        records.pick_suggestion("Employee Name", employee.first)
        records.click_button("View")
        expect(records.rows(f"in {unique_suffix}")).to_have_count(1)
        if can_delete:
            records.click_row_icon(f"in {unique_suffix}", "bi-trash")
            records.confirm_delete()
            expect(records.rows(f"in {unique_suffix}")).to_have_count(0)


@pytest.mark.admin_tasks
def test_attendance_summary_report(hire, sign_in, logged_in_page, unique_suffix):
    employee = hire(login=True)
    _punch_in(sign_in(employee), f"in {unique_suffix}")
    report = BasePage(logged_in_page).go("time/displayAttendanceSummaryReportCriteria")
    report.pick_suggestion("Employee Name", employee.first)
    report.click_button("View")
    expect(logged_in_page.get_by_text(employee.name).first).to_be_visible()
    expect(logged_in_page.get_by_text("Total Duration (Hours)")).to_be_visible()


def test_attendance_settings_are_saved(logged_in_page):
    form = BasePage(logged_in_page).go("attendance/configure")
    switch = logged_in_page.locator(".oxd-switch-wrapper input").last
    before = switch.is_checked()
    try:
        logged_in_page.locator(".oxd-switch-input").last.click()
        form.save()
        form.go("attendance/configure")
        expect(switch).to_be_checked(checked=not before)
    finally:
        form.go("attendance/configure")
        if switch.is_checked() != before:
            logged_in_page.locator(".oxd-switch-input").last.click()
            form.save()


@pytest.mark.employee
def test_future_attendance_date_shows_no_records(hire, sign_in):
    page = sign_in(hire(login=True))
    records = BasePage(page).go("attendance/viewMyAttendanceRecord")
    records.set_date("Date", date(date.today().year + 1, 1, 15))
    records.click_button("View")
    records.verify_no_records()


@pytest.mark.admin_tasks
def test_admin_corrects_an_attendance_record(hire, sign_in, logged_in_page, unique_suffix):
    employee = hire(login=True)
    _punch_in(sign_in(employee), f"in {unique_suffix}")
    records = BasePage(logged_in_page).go("attendance/viewAttendanceRecord")
    records.pick_suggestion("Employee Name", employee.first)
    records.click_button("View")
    records.edit_row(f"in {unique_suffix}")
    logged_in_page.locator("textarea").first.fill(f"corrected {unique_suffix}")
    records.save()
    records.go(f"attendance/viewAttendanceRecord?employeeId={employee.number}&date={date.today().isoformat()}")
    expect(records.rows(f"corrected {unique_suffix}")).to_have_count(1)


@pytest.mark.specialist
def test_project_admin_sees_only_their_own_projects(sign_in, managed_project):
    page = sign_in(managed_project.admin)
    projects = BasePage(page).go("time/viewProjects")
    expect(projects.rows()).to_have_count(1)
    expect(projects.rows(managed_project.name)).to_have_count(1)

    projects.go(f"time/saveProject/{managed_project.other_id}")
    expect(page.get_by_text("Credential Required")).to_be_visible()

    report = projects.go("time/displayProjectReportCriteria")
    report.field("Project Name").locator("input").press_sequentially(managed_project.customer, delay=30)
    expect(page.get_by_role("option")).to_have_text([f"{managed_project.customer} - {managed_project.name}"])


@pytest.mark.specialist
def test_project_admin_maintains_the_activities(sign_in, managed_project, api_admin):
    def activities() -> list[str]:
        return [a["name"] for a in get_json(api_admin, f"time/project/{managed_project.id}/activities")["data"]]

    page = sign_in(managed_project.admin)
    form = BasePage(page).go(f"time/saveProject/{managed_project.id}")
    expect(form.field("Name").locator("input")).to_be_disabled()  # the project itself belongs to the administrator

    page.get_by_role("button", name="Add").click()
    _name_activity(page, "Testing")
    expect(form.rows("Testing")).to_have_count(1)
    assert activities() == ["Testing"]

    form.click_row_icon("Testing", "bi-pencil-fill")
    expect(page.get_by_role("dialog").locator("input")).to_have_value("Testing")
    _name_activity(page, "Reviewing")
    expect(form.rows("Reviewing")).to_have_count(1)
    assert activities() == ["Reviewing"]

    form.click_row_icon("Reviewing", "bi-trash")
    form.confirm_delete()
    expect(form.rows()).to_have_count(0)
    assert activities() == []


def _name_activity(page: Page, name: str) -> None:
    dialog = page.get_by_role("dialog")
    dialog.locator("input").fill(name)
    dialog.get_by_role("button", name="Save").click()
    expect(dialog).to_have_count(0)


@pytest.mark.specialist
def test_project_admin_cannot_add_a_project(sign_in, managed_project, api_admin, undo, unique_suffix):
    """The form opens by its address, so the server has to refuse the save."""
    name = f"Sneaky {unique_suffix}"

    def saved() -> list[dict]:
        return get_json(api_admin, "time/projects", name=name)["data"]

    undo.append(lambda: [remove(api_admin, "time/projects", p["id"]) for p in saved()])
    page = sign_in(managed_project.admin)
    expect(BasePage(page).go("time/viewProjects").rows(managed_project.name)).to_have_count(1)
    expect(page.get_by_role("button", name="Add")).to_have_count(0)

    form = BasePage(page).go("time/saveProject")
    form.fill_text("Name", name)
    form.pick_suggestion("Customer Name", managed_project.customer)
    form.click_button("Save")
    form.verify_toast("Unauthorized")
    assert saved() == []


@pytest.mark.specialist
def test_project_admin_reports_on_logged_hours(worker, sign_in, managed_project, api_admin):
    expect_status(api_admin.post(f"{API}/time/project/{managed_project.id}/activities", data={"name": "Testing"}), 200)
    _fill_timesheet(sign_in(worker()), managed_project.name, "Testing", "6:30")

    page = sign_in(managed_project.admin)
    report = BasePage(page).go("time/displayProjectReportCriteria")
    report.pick_suggestion("Project Name", managed_project.name)
    report.click_button("View")
    expect(page.get_by_text("Total Duration (Hours): 6.50")).to_be_visible()
