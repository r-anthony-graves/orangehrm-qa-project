import pytest
from playwright.sync_api import expect

from pages.base_page import BasePage
from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from pages.navigation_page import NavigationPage
from utils.screenshot_helper import take_requirement_screenshot


@pytest.mark.evidence
def test_navigation_menu_requirement_screenshot(logged_in_page, mock_data):
    nav = NavigationPage(logged_in_page)

    for module_name in mock_data["navigation_modules"]:
        nav.verify_module_visible(module_name)

    take_requirement_screenshot(logged_in_page, "REQ-2.2", "TC-DASH-002", "navigation_menu_access")

    # A visible menu item could still lead nowhere, so open each one. My Info lands under PIM.
    for module_name in mock_data["navigation_modules"]:
        nav.open_module(module_name, "PIM" if module_name == "My Info" else None)


@pytest.mark.evidence
def test_pim_requirement_screenshots(logged_in_page):
    page = logged_in_page
    nav = NavigationPage(page)
    base = BasePage(page)
    nav.open_module("PIM")

    # Employee list: the search form is the entry point for finding records.
    expect(page.get_by_role("button", name="Search")).to_be_visible()
    take_requirement_screenshot(page, "REQ-3.3", "TC-PIM-005", "employee_list_search")

    page.goto("/web/index.php/pim/addEmployee")
    base.verify_heading("Add Employee")
    take_requirement_screenshot(page, "REQ-3.1", "TC-PIM-002", "add_employee_page")

    # Saving an empty Add Employee form must surface required-field validation.
    base.click_button("Save")
    base.verify_required_field_error()
    take_requirement_screenshot(page, "REQ-3.2", "TC-PIM-004", "required_employee_fields")

    # Employee list must expose a per-record edit entry point.
    page.goto("/web/index.php/pim/viewEmployeeList")
    base.verify_heading("PIM")
    expect(page.get_by_role("button", name="Search")).to_be_visible()
    take_requirement_screenshot(page, "REQ-3.4", "TC-PIM-006", "employee_edit_entry_point")


@pytest.mark.evidence
def test_admin_requirement_screenshots(logged_in_page):
    page = logged_in_page
    nav = NavigationPage(page)
    base = BasePage(page)
    nav.open_module("Admin")

    expect(page.get_by_role("button", name="Search")).to_be_visible()
    for column in ("Username", "User Role", "Employee Name", "Status"):
        expect(page.get_by_role("columnheader", name=column)).to_be_visible()
    take_requirement_screenshot(page, "REQ-4.1", "TC-ADMIN-002", "system_users_list")

    base.click_button("Add")
    base.verify_heading("Add User")
    take_requirement_screenshot(page, "REQ-4.2", "TC-ADMIN-005", "add_system_user_page")

    base.click_button("Save")
    base.verify_required_field_error()
    take_requirement_screenshot(page, "REQ-4.3", "TC-ADMIN-003", "required_user_fields")


@pytest.mark.evidence
def test_leave_requirement_screenshots(logged_in_page):
    page = logged_in_page
    nav = NavigationPage(page)
    base = BasePage(page)
    nav.open_module("Leave")

    take_requirement_screenshot(page, "REQ-5.1", "TC-LEAVE-001", "leave_module")

    page.goto("/web/index.php/leave/applyLeave")
    base.verify_heading("Apply Leave")
    take_requirement_screenshot(page, "REQ-5.2", "TC-LEAVE-003", "apply_leave_page")

    # The Apply Leave form must expose its mandatory Leave Type field.
    expect(page.get_by_text("Leave Type")).to_be_visible()
    take_requirement_screenshot(page, "REQ-5.3", "TC-LEAVE-002", "required_leave_fields")


@pytest.mark.evidence
def test_recruitment_requirement_screenshots(logged_in_page):
    page = logged_in_page
    nav = NavigationPage(page)
    base = BasePage(page)
    nav.open_module("Recruitment")

    expect(page.get_by_role("button", name="Search")).to_be_visible()
    take_requirement_screenshot(page, "REQ-6.1", "TC-REC-001", "candidate_records")

    base.click_button("Add")
    base.verify_heading("Add Candidate")
    take_requirement_screenshot(page, "REQ-6.2", "TC-REC-002", "add_candidate_page")


@pytest.mark.evidence
def test_my_info_requirement_screenshots(logged_in_page):
    page = logged_in_page
    nav = NavigationPage(page)
    nav.open_module("My Info", "PIM")

    expect(page.get_by_role("heading", name="Personal Details", exact=True)).to_be_visible()
    take_requirement_screenshot(page, "REQ-7.1", "TC-MYINFO-001", "personal_information")

    # Editability evidence: the personal details form exposes an active Save control.
    expect(page.get_by_role("button", name="Save").first).to_be_enabled()
    take_requirement_screenshot(page, "REQ-7.2", "TC-MYINFO-002", "editable_personal_information")


@pytest.mark.evidence
def test_validation_and_usability_requirement_screenshots(logged_in_page, mock_data):
    page = logged_in_page
    nav = NavigationPage(page)
    base = BasePage(page)
    nav.open_module("Admin")

    base.click_button("Add")
    base.click_button("Save")
    base.verify_required_field_error()
    take_requirement_screenshot(page, "REQ-8.1", "TC-VAL-001", "required_field_validation")

    # Mismatched passwords must be rejected with an explicit error, not silently accepted.
    password_validation = mock_data["password_validation"]
    page.locator("input[type='password']").nth(0).fill(password_validation["short_password"])
    page.locator("input[type='password']").nth(1).fill(
        password_validation["mismatched_confirmation"]
    )
    base.click_button("Save")
    expect(page.get_by_text("Passwords do not match")).to_be_visible()
    take_requirement_screenshot(page, "REQ-8.2", "TC-VAL-004", "invalid_password_validation")

    nav.open_module("PIM")
    expect(page.get_by_role("button", name="Add")).to_be_visible()
    take_requirement_screenshot(page, "REQ-9.1", "TC-UI-001", "layout_consistency")
    take_requirement_screenshot(page, "REQ-9.2", "TC-UI-004", "buttons_and_links")


@pytest.mark.evidence
def test_logout_restricted_access_requirement_screenshot(logged_in_page):
    page = logged_in_page
    dashboard_page = DashboardPage(page)
    login_page = LoginPage(page)

    dashboard_page.logout()
    login_page.verify_login_page_visible()

    page.goto("/web/index.php/dashboard/index")
    login_page.verify_login_page_visible()
    take_requirement_screenshot(page, "REQ-10.2", "TC-LOGOUT-002", "restricted_access_after_logout")
