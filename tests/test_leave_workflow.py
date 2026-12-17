"""End-to-end leave workflow: an employee applies, their supervisor approves, the employee sees it.

Local stack only (it writes data) and needs the seed data: ``python scripts/seed_local_data.py``.
The employee is ``seed.ess4``, a direct report of ``seed.supervisor``. Data is chosen and removed
through the API; the behaviour under test is driven through the UI.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass
from datetime import date, timedelta
from typing import Any, Iterator

import pytest
from playwright.sync_api import APIRequestContext, Page, Playwright, expect

from pages.dashboard_page import DashboardPage
from pages.leave_page import LeavePage
from pages.login_page import LoginPage
from utils.api_client import API, expect_status, get_json, open_session
from utils.screenshot_helper import take_requirement_screenshot

logger = logging.getLogger(__name__)

EMPLOYEE_USER = "seed.ess4"
SUPERVISOR_USER = "seed.supervisor"
LEAVE_TYPE = "Annual Leave"
# Leave statuses that occupy a date: pending approval, scheduled (approved), taken.
ACTIVE_STATUSES = (1, 2, 3)


@dataclass(frozen=True)
class LeaveSlot:
    """A date the employee has no active leave on, plus what is needed to find the request again."""

    day: date
    employee_name: str


def _active_requests(employee: APIRequestContext, start: date, end: date) -> list[dict[str, Any]]:
    """The signed-in employee's own pending, scheduled and taken requests between two dates."""
    statuses = "&".join(f"statuses[]={status}" for status in ACTIVE_STATUSES)
    path = f"leave/leave-requests?{statuses}&fromDate={start}&toDate={end}&limit=50"
    return get_json(employee, path)["data"]


def _first_free_weekday(employee: APIRequestContext) -> date:
    """First weekday, at least three weeks out, with no active request (overlaps are rejected)."""
    start = date.today() + timedelta(days=21)
    end = start + timedelta(days=60)
    taken: set[date] = set()
    for request in _active_requests(employee, start, end):
        first = date.fromisoformat(request["dates"]["fromDate"])
        last = date.fromisoformat(request["dates"]["toDate"] or request["dates"]["fromDate"])
        taken.update(first + timedelta(days=offset) for offset in range((last - first).days + 1))
    for offset in range((end - start).days + 1):
        day = start + timedelta(days=offset)
        if day.weekday() < 5 and day not in taken:
            return day
    raise AssertionError(f"no free weekday for {EMPLOYEE_USER} between {start} and {end}")


@pytest.fixture
def leave_slot(seed_loaded: None, playwright: Playwright, base_url: str, seed_password: str) -> Iterator[LeaveSlot]:
    """Pick a free date and, afterwards, cancel whatever the test booked on it (restores the balance)."""
    employee = open_session(playwright, base_url, EMPLOYEE_USER, seed_password)
    try:
        me = get_json(employee, "pim/myself")["data"]
        slot = LeaveSlot(day=_first_free_weekday(employee), employee_name=f"{me['firstName']} {me['lastName']}")
        logger.info("leave slot for %s: %s", slot.employee_name, slot.day)
        try:
            yield slot
        finally:
            _cancel_leave_on(playwright, base_url, seed_password, employee, slot.day)
    finally:
        employee.dispose()


def _cancel_leave_on(playwright: Playwright, base_url: str, password: str,
                     employee: APIRequestContext, day: date) -> None:
    leftovers = _active_requests(employee, day, day)
    if not leftovers:
        return
    admin = open_session(playwright, base_url, "seed.admin", password)
    try:
        for request in leftovers:
            path = f"{API}/leave/employees/leave-requests/{request['id']}"
            expect_status(admin.put(path, data={"action": "CANCEL"}), 200)
            logger.info("cancelled leave request %s on %s", request["id"], day)
    finally:
        admin.dispose()


def _sign_in(page: Page, username: str, password: str) -> None:
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(username, password)
    DashboardPage(page).verify_dashboard_loaded()
    logger.info("signed in as %s", username)


@pytest.mark.e2e
@pytest.mark.regression
@pytest.mark.supervisor
def test_supervisor_approves_employee_leave_request(page: Page, new_context, leave_slot: LeaveSlot,
                                                    seed_password: str, unique_suffix: str) -> None:
    """TC-LEAVE-004 / TC-LEAVE-005: REQ-5.2 (apply for leave) and REQ-5.4 (approve leave)."""
    comment = f"e2e-{unique_suffix}"
    day = leave_slot.day
    # The employee uses the `page` fixture so a failure screenshot of their view lands in the report;
    # the supervisor gets a separate context, so the two sessions cannot share cookies.
    employee = LeavePage(page)
    supervisor = LeavePage(new_context().new_page())

    _sign_in(employee.page, EMPLOYEE_USER, seed_password)
    employee.apply_for_leave(LEAVE_TYPE, day, comment)
    employee.open_my_leave()
    employee.filter_by_date(day)
    expect(employee.request_row(comment)).to_contain_text("Pending Approval")

    _sign_in(supervisor.page, SUPERVISOR_USER, seed_password)
    supervisor.open_leave_list()
    supervisor.filter_by_date(day)
    expect(supervisor.request_row(comment)).to_contain_text(leave_slot.employee_name)
    supervisor.approve(comment)
    # The list is filtered to "Pending Approval", so an approved request must leave the queue.
    supervisor.click_button("Search")
    expect(supervisor.request_row(comment)).to_have_count(0)

    # The outcome that matters: the employee sees their leave as approved ("Scheduled").
    employee.open_my_leave()
    employee.filter_by_date(day)
    expect(employee.request_row(comment)).to_contain_text("Scheduled")
    take_requirement_screenshot(employee.page, "REQ-5.4", "TC-LEAVE-005", "leave_approved_seen_by_employee")
