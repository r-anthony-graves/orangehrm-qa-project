from playwright.sync_api import expect

from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from utils.screenshot_helper import take_requirement_screenshot


def login_as_admin(page, mock_data):
    login_page = LoginPage(page)
    dashboard_page = DashboardPage(page)
    valid_admin = mock_data["users"]["valid_admin"]
    login_page.open()
    login_page.login(valid_admin["username"], valid_admin["password"])
    dashboard_page.verify_dashboard_loaded()


def open_module(page, module_name: str, heading_name: str | None = None):
    page.get_by_text(module_name, exact=True).click()
    expect(page.get_by_role("heading", name=heading_name or module_name, exact=True)).to_be_visible()


def click_button(page, button_name: str):
    page.get_by_role("button", name=button_name).first.click()


def test_navigation_menu_requirement_screenshot(page, mock_data):
    login_as_admin(page, mock_data)

    for module_name in mock_data["navigation_modules"]:
        expect(page.get_by_text(module_name, exact=True)).to_be_visible()

    take_requirement_screenshot(page, "REQ-2.2", "TC-DASH-002", "navigation_menu_access")


def test_pim_requirement_screenshots(page, mock_data):
    login_as_admin(page, mock_data)
    open_module(page, "PIM")

    take_requirement_screenshot(page, "REQ-3.3", "TC-PIM-005", "employee_list_search")

    page.goto("/web/index.php/pim/addEmployee")
    expect(page.get_by_role("heading", name="Add Employee")).to_be_visible()
    take_requirement_screenshot(page, "REQ-3.1", "TC-PIM-002", "add_employee_page")

    click_button(page, "Save")
    expect(page.get_by_text("Required").first).to_be_visible()
    take_requirement_screenshot(page, "REQ-3.2", "TC-PIM-004", "required_employee_fields")

    page.goto("/web/index.php/pim/viewEmployeeList")
    expect(page.get_by_role("heading", name="PIM")).to_be_visible()
    take_requirement_screenshot(page, "REQ-3.4", "TC-PIM-006", "employee_edit_entry_point")


def test_admin_requirement_screenshots(page, mock_data):
    login_as_admin(page, mock_data)
    open_module(page, "Admin")

    take_requirement_screenshot(page, "REQ-4.1", "TC-ADMIN-002", "system_users_list")

    click_button(page, "Add")
    expect(page.get_by_role("heading", name="Add User")).to_be_visible()
    take_requirement_screenshot(page, "REQ-4.2", "TC-ADMIN-005", "add_system_user_page")

    click_button(page, "Save")
    expect(page.get_by_text("Required").first).to_be_visible()
    take_requirement_screenshot(page, "REQ-4.3", "TC-ADMIN-003", "required_user_fields")


def test_leave_requirement_screenshots(page, mock_data):
    login_as_admin(page, mock_data)
    open_module(page, "Leave")

    take_requirement_screenshot(page, "REQ-5.1", "TC-LEAVE-001", "leave_module")

    page.goto("/web/index.php/leave/applyLeave")
    expect(page.get_by_role("heading", name="Apply Leave")).to_be_visible()
    take_requirement_screenshot(page, "REQ-5.2", "TC-LEAVE-003", "apply_leave_page")

    take_requirement_screenshot(page, "REQ-5.3", "TC-LEAVE-002", "required_leave_fields")


def test_recruitment_requirement_screenshots(page, mock_data):
    login_as_admin(page, mock_data)
    open_module(page, "Recruitment")

    take_requirement_screenshot(page, "REQ-6.1", "TC-REC-001", "candidate_records")

    click_button(page, "Add")
    expect(page.get_by_role("heading", name="Add Candidate")).to_be_visible()
    take_requirement_screenshot(page, "REQ-6.2", "TC-REC-002", "add_candidate_page")


def test_my_info_requirement_screenshots(page, mock_data):
    login_as_admin(page, mock_data)
    open_module(page, "My Info", "PIM")

    expect(page.get_by_role("heading", name="Personal Details", exact=True)).to_be_visible()
    take_requirement_screenshot(page, "REQ-7.1", "TC-MYINFO-001", "personal_information")
    take_requirement_screenshot(page, "REQ-7.2", "TC-MYINFO-002", "editable_personal_information")


def test_validation_and_usability_requirement_screenshots(page, mock_data):
    login_as_admin(page, mock_data)
    open_module(page, "Admin")

    click_button(page, "Add")
    click_button(page, "Save")
    expect(page.get_by_text("Required").first).to_be_visible()
    take_requirement_screenshot(page, "REQ-8.1", "TC-VAL-001", "required_field_validation")

    password_validation = mock_data["password_validation"]
    page.locator("input[type='password']").nth(0).fill(password_validation["short_password"])
    page.locator("input[type='password']").nth(1).fill(
        password_validation["mismatched_confirmation"]
    )
    take_requirement_screenshot(page, "REQ-8.2", "TC-VAL-004", "invalid_password_validation")

    open_module(page, "PIM")
    take_requirement_screenshot(page, "REQ-9.1", "TC-UI-001", "layout_consistency")
    take_requirement_screenshot(page, "REQ-9.2", "TC-UI-004", "buttons_and_links")


def test_logout_restricted_access_requirement_screenshot(page, mock_data):
    login_page = LoginPage(page)
    dashboard_page = DashboardPage(page)
    valid_admin = mock_data["users"]["valid_admin"]

    login_page.open()
    login_page.login(valid_admin["username"], valid_admin["password"])
    dashboard_page.verify_dashboard_loaded()

    dashboard_page.logout()
    login_page.verify_login_page_visible()

    page.goto("/web/index.php/dashboard/index")
    login_page.verify_login_page_visible()
    take_requirement_screenshot(page, "REQ-10.2", "TC-LOGOUT-002", "restricted_access_after_logout")
