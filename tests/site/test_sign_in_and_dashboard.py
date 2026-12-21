"""Sign-in, sign-out, the dashboard, the menus and who may open what."""

from __future__ import annotations

import pytest
from playwright.sync_api import expect

from pages.base_page import BasePage
from pages.login_page import LoginPage
from utils.settle import settle

pytestmark = [pytest.mark.e2e, pytest.mark.regression]


@pytest.mark.employee
def test_back_button_after_logout_shows_no_data(hire, sign_in):
    """TS-LOGOUT-004: going back after signing out must not show the previous page's data."""
    person = hire(login=True)
    page = sign_in(person)
    BasePage(page).go("pim/viewMyDetails")
    expect(page.get_by_placeholder("First Name")).to_have_value(person.first)
    page.locator(".oxd-userdropdown-tab").click()
    page.get_by_role("menuitem", name="Logout").click()
    page.wait_for_url("**/auth/login")

    page.go_back()

    settle(page)

    expect(page.get_by_role("button", name="Login")).to_be_visible()
    expect(page.get_by_placeholder("First Name")).to_have_count(0)


@pytest.mark.parametrize("username, password, missing", [
    ("seed.admin", "", "Password"), ("", "something", "Username"),
], ids=["blank-password", "blank-username"])
def test_one_blank_sign_in_field(page, username, password, missing):
    """TC-LOGIN-004."""
    login = LoginPage(page)
    login.open()
    login.login(username, password)
    expect(login.field_error(missing)).to_have_text("Required")
    expect(page.get_by_text("Required", exact=True)).to_have_count(1)


def test_password_is_masked(page):
    """TS-LOGIN-005."""
    login = LoginPage(page)
    login.open()
    login.password_input.fill("secret")
    expect(login.password_input).to_have_attribute("type", "password")


def test_forgotten_password_page_opens(page):
    """Only the page: sending the reset email needs a mail server, which the local setup doesn't have."""
    LoginPage(page).open()
    page.get_by_text("Forgot your password?").click()
    page.wait_for_url("**/auth/requestPasswordResetCode")
    expect(page.locator("#app")).not_to_be_empty()


def test_dashboard_widgets_are_shown(logged_in_page):
    """TS-DASH-002."""
    BasePage(logged_in_page).go("dashboard/index")
    for widget in ("Time at Work", "My Actions", "Quick Launch", "Buzz Latest Posts",
                   "Employees on Leave Today", "Employee Distribution by Sub Unit",
                   "Employee Distribution by Location"):
        expect(logged_in_page.get_by_text(widget, exact=True)).to_be_visible()


@pytest.mark.parametrize("shortcut, path", [
    ("Assign Leave", "leave/assignLeave"), ("Leave List", "leave/viewLeaveList"),
    ("Timesheets", "time/viewEmployeeTimesheet"), ("Apply Leave", "leave/applyLeave"),
    ("My Leave", "leave/viewMyLeaveList"), ("My Timesheet", "time/viewMyTimesheet"),
])
def test_quick_launch_shortcuts(logged_in_page, shortcut, path):
    BasePage(logged_in_page).go("dashboard/index")
    logged_in_page.locator(f'button[title="{shortcut}"]').click()
    logged_in_page.wait_for_url(f"**/{path}*")


def test_menu_search_filters_the_modules(logged_in_page):
    logged_in_page.locator(".oxd-main-menu-search input").fill("Lea")
    expect(logged_in_page.locator(".oxd-main-menu-item")).to_have_text(["Leave"])


def test_about_shows_the_version(logged_in_page):
    logged_in_page.locator(".oxd-userdropdown-tab").click()
    logged_in_page.get_by_role("menuitem", name="About").click()
    expect(logged_in_page.get_by_role("dialog").get_by_text("OrangeHRM OS 5.9.1")).to_be_visible()


@pytest.mark.employee
def test_employee_sees_only_their_own_menus(hire, sign_in):
    page = sign_in(hire(login=True))
    menu = page.locator(".oxd-main-menu-item")
    expect(menu.filter(has_text="My Info")).to_have_count(1)
    for module in ("Admin", "PIM", "Recruitment", "Maintenance"):
        expect(menu.filter(has_text=module)).to_have_count(0)


@pytest.mark.parametrize("path", [
    "admin/viewSystemUsers", "pim/viewEmployeeList", "recruitment/viewCandidates", "leave/assignLeave",
    "maintenance/purgeEmployee", "performance/searchPerformanceReview", "time/viewProjects", "claim/viewEvents",
])
@pytest.mark.employee
def test_employee_cannot_open_admin_screens(hire, sign_in, path):
    """Typing the address directly must be refused, not only hidden from the menu."""
    page = sign_in(hire(login=True))
    response = page.goto(f"/web/index.php/{path}")
    settle(page)
    assert response is not None and response.status == 403, f"HTTP {response and response.status} at {page.url}"


def test_leave_options_are_shown(logged_in_page):
    """TS-LEAVE-002."""
    BasePage(logged_in_page).go("leave/viewLeaveList")
    bar = logged_in_page.locator(".oxd-topbar-body-nav")
    for option in ("Apply", "My Leave", "Entitlements", "Reports", "Configure", "Leave List", "Assign Leave"):
        expect(bar.get_by_text(option, exact=True)).to_be_visible()
