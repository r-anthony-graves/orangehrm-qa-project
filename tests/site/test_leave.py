"""Leave: entitlements, applying, assigning, deciding, cancelling, reports and settings."""

from __future__ import annotations

import re
from datetime import date, timedelta

import pytest
from playwright.sync_api import Page, expect

from pages.base_page import BasePage
from pages.leave_page import LeavePage
from tests.site.conftest import Person
from utils.api_client import API, expect_status, get_json

pytestmark = [pytest.mark.e2e, pytest.mark.regression]

LEAVE_TYPE = "Annual Leave"


def _weekday() -> date:
    """A weekday in the current leave year, away from its last days where possible."""
    day = date(date.today().year, 6, 1)
    while day.weekday() >= 5:
        day += timedelta(days=1)
    return day


@pytest.fixture
def entitle(api_admin):
    """Give an employee annual leave for this year."""
    def _entitle(person: Person, days: int = 5) -> None:
        types = get_json(api_admin, "leave/leave-types", limit=0)["data"]
        year = date.today().year
        expect_status(api_admin.post(f"{API}/leave/leave-entitlements", data={
            "empNumber": person.number, "leaveTypeId": next(t["id"] for t in types if t["name"] == LEAVE_TYPE),
            "fromDate": f"{year}-01-01", "toDate": f"{year}-12-31", "entitlement": days}), 200)
    return _entitle


def _my_leave(page: Page, comment: str):
    leave = LeavePage(page)
    leave.open_my_leave()
    leave.filter_by_date(_weekday())
    return leave.request_row(comment)


@pytest.mark.supervisor
def test_supervisor_rejects_a_leave_request(hire, sign_in, entitle, unique_suffix):
    boss = hire(login=True)
    employee = hire(login=True, supervisor=boss)
    entitle(employee)
    own = LeavePage(sign_in(employee))
    own.apply_for_leave(LEAVE_TYPE, _weekday(), unique_suffix)

    other = LeavePage(sign_in(boss))
    other.open_leave_list()
    other.filter_by_date(_weekday())
    other.request_row(unique_suffix).get_by_role("button", name="Reject").click()
    other.verify_toast("Successfully Updated")

    expect(_my_leave(own.page, unique_suffix)).to_contain_text("Rejected")


@pytest.mark.employee
def test_employee_cancels_their_own_request(hire, sign_in, entitle, unique_suffix):
    employee = hire(login=True)
    entitle(employee)
    own = LeavePage(sign_in(employee))
    own.apply_for_leave(LEAVE_TYPE, _weekday(), unique_suffix)
    _my_leave(own.page, unique_suffix).get_by_role("button", name="Cancel").click()
    own.verify_toast("Successfully Updated")
    expect(_my_leave(own.page, unique_suffix)).to_contain_text("Cancelled")


@pytest.mark.employee
def test_overlapping_leave_is_refused(hire, sign_in, entitle, unique_suffix):
    employee = hire(login=True)
    entitle(employee)
    own = LeavePage(sign_in(employee))
    own.apply_for_leave(LEAVE_TYPE, _weekday(), unique_suffix)
    own.page.goto(own.APPLY_URL, wait_until="networkidle")
    own.select_option("Leave Type", LEAVE_TYPE)
    own.set_date("From Date", _weekday())
    own.set_date("To Date", _weekday())
    own.click_button("Apply")
    expect(own.page.get_by_text("Overlapping Leave Request(s) Found")).to_be_visible()


@pytest.mark.employee
def test_apply_leave_required_fields(hire, sign_in, entitle):
    """TS-LEAVE-005 and TS-LEAVE-006: leave type and both dates must be given."""
    employee = hire(login=True)
    entitle(employee)
    form = BasePage(sign_in(employee)).go("leave/applyLeave")
    form.click_button("Apply")
    for label in ("Leave Type", "From Date", "To Date"):
        expect(form.field_error(label)).to_have_text("Required")


@pytest.mark.employee
def test_apply_leave_rejects_dates_in_the_wrong_order(hire, sign_in, entitle):
    employee = hire(login=True)
    entitle(employee)
    form = BasePage(sign_in(employee)).go("leave/applyLeave")
    form.set_date("From Date", _weekday())
    form.set_date("To Date", _weekday() - timedelta(days=7))
    expect(form.field_error("To Date")).to_have_text("To date should be after from date")


@pytest.mark.employee
def test_employee_without_entitlement_cannot_apply(hire, sign_in):
    page = sign_in(hire(login=True))
    BasePage(page).go("leave/applyLeave")
    expect(page.get_by_text("No Leave Types with Leave Balance")).to_be_visible()


@pytest.mark.admin_tasks
def test_admin_assigns_leave(logged_in_page, hire, sign_in, entitle, unique_suffix):
    employee = hire(login=True)
    entitle(employee)
    form = BasePage(logged_in_page).go("leave/assignLeave")
    form.pick_suggestion("Employee Name", employee.first)
    form.select_option("Leave Type", LEAVE_TYPE)
    form.set_date("From Date", _weekday())
    form.set_date("To Date", _weekday())
    form.field("Comments").locator("textarea").fill(unique_suffix)
    form.save("Assign")

    expect(_my_leave(sign_in(employee), unique_suffix)).to_contain_text("Taken")  # the date has passed


def test_entitlement_can_be_added_edited_and_deleted(logged_in_page, hire):
    person = hire()
    form = BasePage(logged_in_page).go("leave/addLeaveEntitlement")
    form.pick_suggestion("Employee Name", person.first)
    form.select_option("Leave Type", LEAVE_TYPE)
    form.fill_text("Entitlement", "7")
    form.click_button("Save")
    logged_in_page.get_by_role("button", name="Confirm").click()
    form.verify_toast("Successfully Saved")
    expect(form.rows(re.compile(r"7$"))).to_have_count(1)

    form.edit_row(LEAVE_TYPE)
    form.fill_text("Entitlement", "9")
    form.click_button("Save")  # returns to the list at once, so the success message may not be seen
    expect(form.rows(re.compile(r"9$"))).to_have_count(1)

    form.click_row_icon(LEAVE_TYPE, "bi-trash")
    form.confirm_delete()
    expect(form.rows(LEAVE_TYPE)).to_have_count(0)


def test_entitlement_required_fields(logged_in_page):
    form = BasePage(logged_in_page).go("leave/addLeaveEntitlement")
    form.click_button("Save")
    for label in ("Employee Name", "Leave Type", "Entitlement"):
        expect(form.field_error(label)).to_have_text("Required")


@pytest.mark.admin_tasks
def test_leave_reports_show_the_entitlement(logged_in_page, hire, sign_in, entitle):
    employee = hire(login=True)
    entitle(employee, 5)
    report = BasePage(logged_in_page).go("leave/viewLeaveBalanceReport")
    logged_in_page.get_by_text("Employee", exact=True).last.click()
    report.pick_suggestion("Employee Name", employee.first)
    report.click_button("Generate")
    expect(logged_in_page.get_by_text(LEAVE_TYPE).first).to_be_visible()
    expect(logged_in_page.get_by_text("5.00").first).to_be_visible()

    page = sign_in(employee)
    BasePage(page).go("leave/viewMyLeaveBalanceReport").click_button("Generate")
    expect(page.get_by_text("5.00").first).to_be_visible()


@pytest.mark.parametrize("path", ["leave/defineWorkWeek", "leave/defineLeavePeriod"])
def test_leave_settings_can_be_saved(logged_in_page, path):
    """Saved without changes, because every employee's leave depends on these settings."""
    BasePage(logged_in_page).go(path).save()
