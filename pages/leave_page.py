"""Page object for the Leave module: apply (employee), My Leave (employee) and Leave List (approver)."""

from __future__ import annotations

from datetime import date

from playwright.sync_api import Locator, expect

from pages.base_page import BasePage


class LeavePage(BasePage):
    """Leave screens.

    The list screens default to the *current* leave period, so a request dated next year is hidden
    until the date filter is set. ``filter_by_date`` always sets it rather than relying on the default.
    """

    APPLY_URL = "/web/index.php/leave/applyLeave"
    MY_LEAVE_URL = "/web/index.php/leave/viewMyLeaveList"
    LEAVE_LIST_URL = "/web/index.php/leave/viewLeaveList"

    def _field(self, label: str) -> Locator:
        """The input group (label + control) with exactly this label."""
        return self.page.locator(".oxd-input-group", has=self.page.get_by_text(label, exact=True))

    def _set_date(self, label: str, value: date) -> None:
        field = self._field(label).locator("input")
        field.fill(value.isoformat())
        field.press("Tab")  # commit the value and close the date picker

    def apply_for_leave(self, leave_type: str, day: date, comment: str) -> None:
        """Submit a one-day leave request and wait for the success message."""
        self.page.goto(self.APPLY_URL)
        self.verify_heading("Apply Leave")
        self._field("Leave Type").locator(".oxd-select-text").click()
        self.page.get_by_role("option", name=leave_type).click()
        self._set_date("From Date", day)
        self._set_date("To Date", day)
        self._field("Comments").locator("textarea").fill(comment)
        self.click_button("Apply")
        self.verify_toast("Successfully Saved")

    def open_my_leave(self) -> None:
        with self.list_loads("leave/leave-requests"):
            self.page.goto(self.MY_LEAVE_URL)
        self.verify_heading("My Leave List")

    def open_leave_list(self) -> None:
        with self.list_loads("leave/employees/leave-requests"):
            self.page.goto(self.LEAVE_LIST_URL)
        self.verify_heading("Leave List")

    def filter_by_date(self, day: date) -> None:
        self._set_date("From Date", day)
        self._set_date("To Date", day)
        self.click_button("Search")

    def request_row(self, comment: str) -> Locator:
        """The result row carrying this (unique) comment."""
        return self.page.locator(".oxd-table-card").filter(has_text=comment)

    def approve(self, comment: str) -> None:
        self.request_row(comment).get_by_role("button", name="Approve").click()
        self.verify_toast("Successfully Updated")

    def verify_toast(self, text: str) -> None:
        expect(self.page.locator(".oxd-toast").filter(has_text=text)).to_be_visible()
