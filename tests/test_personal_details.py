"""Personal-details e2e: My Info (REQ-7.2) and PIM employee edit (REQ-3.4).

Both save data, so they are local-only. My Info restores the original value afterwards; the PIM
test edits a throwaway employee created and deleted through the API.
"""

from __future__ import annotations

import pytest
from playwright.sync_api import expect

from pages.base_page import BasePage
from pages.navigation_page import NavigationPage
from utils.api_client import API, expect_status
from utils.screenshot_helper import take_requirement_screenshot


def _middle_name(page):
    return page.get_by_placeholder("Middle Name")


def _wait_for_form_data(page):
    """The form renders empty and is filled by an API call; editing before that gets overwritten."""
    expect(page.get_by_placeholder("First Name")).not_to_have_value("")


@pytest.mark.e2e
@pytest.mark.regression
def test_my_info_update_persists_after_reload(logged_in_page, local_only, unique_suffix):
    """TC-MYINFO-003 / TC-UI-002: a saved change is confirmed and still there after a reload."""
    page = logged_in_page
    base = BasePage(page)
    NavigationPage(page).open_module("My Info", "PIM")
    expect(page.get_by_role("heading", name="Personal Details", exact=True)).to_be_visible()
    _wait_for_form_data(page)
    original = _middle_name(page).input_value()
    new_value = f"E{unique_suffix}"
    try:
        _middle_name(page).fill(new_value)
        base.click_button("Save")
        base.verify_saved_toast()

        page.reload(wait_until="domcontentloaded")
        _wait_for_form_data(page)
        expect(_middle_name(page)).to_have_value(new_value)
        take_requirement_screenshot(page, "REQ-7.2", "TC-MYINFO-003", "personal_details_persisted")
    finally:
        page.goto(page.url, wait_until="domcontentloaded")
        _wait_for_form_data(page)
        _middle_name(page).fill(original)
        base.click_button("Save")
        base.verify_saved_toast()


@pytest.mark.e2e
@pytest.mark.regression
def test_pim_edit_employee_saves_changes(logged_in_page, api_admin, cleanup, unique_suffix):
    """TC-PIM-007: editing an employee's details and saving persists the change (REQ-3.4)."""
    created = expect_status(api_admin.post(f"{API}/pim/employees", data={
        "firstName": "Edit", "lastName": f"E2e{unique_suffix}"}), 200).json()["data"]
    emp_number = created["empNumber"]
    cleanup["pim/employees"].append(emp_number)
    page = logged_in_page
    base = BasePage(page)
    page.goto(f"/web/index.php/pim/viewPersonalDetails/empNumber/{emp_number}", wait_until="domcontentloaded")
    expect(page.get_by_role("heading", name="Personal Details", exact=True)).to_be_visible()

    _wait_for_form_data(page)
    _middle_name(page).fill("Edited")
    base.click_button("Save")
    base.verify_saved_toast()

    page.reload(wait_until="domcontentloaded")
    _wait_for_form_data(page)
    expect(_middle_name(page)).to_have_value("Edited")
    take_requirement_screenshot(page, "REQ-3.4", "TC-PIM-007", "employee_edit_saved")
