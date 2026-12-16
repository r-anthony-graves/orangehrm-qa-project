"""Admin: users, organization and settings. Shared settings are put back afterwards."""

from __future__ import annotations

import pytest
from playwright.sync_api import expect

from pages.admin_page import AdminPage
from pages.base_page import BasePage
from pages.login_page import LoginPage
from utils.api_client import API, expect_status, get_json

pytestmark = [pytest.mark.e2e, pytest.mark.regression]


def test_disabled_user_cannot_sign_in(logged_in_page, hire, page):
    person = hire(login=True)
    users = AdminPage(logged_in_page)
    users.open_users()
    users.search_username(person.username)
    expect(users.rows()).to_have_count(1)
    users.edit_row(person.username)
    users.select_option("Status", "Disabled")
    users.save()

    login = LoginPage(page)
    login.open()
    login.login(person.username, person.password)
    expect(page.get_by_text("Account disabled")).to_be_visible()


def test_user_can_be_deleted(logged_in_page, api_admin, hire):
    person = hire(login=True)
    users = AdminPage(logged_in_page)
    users.open_users()
    users.search_username(person.username)
    expect(users.rows()).to_have_count(1)
    users.click_row_icon(person.username, "bi-trash")
    users.confirm_delete()
    assert get_json(api_admin, "admin/users", username=person.username)["data"] == []


def test_duplicate_username_is_rejected(logged_in_page):
    form = AdminPage(logged_in_page)
    form.open_add_user()
    form.fill_text("Username", "seed.admin")
    expect(form.field_error("Username")).to_have_text("Already exists")


@pytest.mark.parametrize("password, message", [
    ("Sh0rt!", "Should have at least 8 characters"),
    ("alllowercase1!", "minimum 1 upper-case letter"),
    ("NoNumbersHere!", "minimum 1 number"),
    ("NoSpecial123", "minimum 1 special character"),
])
def test_weak_password_is_rejected(logged_in_page, password, message):
    form = AdminPage(logged_in_page)
    form.open_add_user()
    form.fill_text("Password", password)
    expect(form.field_error("Password")).to_contain_text(message)


@pytest.fixture
def unit_name(api_admin, undo, unique_suffix) -> str:
    """A name for a temporary organization unit, which is deleted afterwards if it still exists."""
    name = f"Unit {unique_suffix}"

    def delete_leftovers() -> None:
        for unit in get_json(api_admin, "admin/subunits")["data"]:
            if name in unit["name"]:
                expect_status(api_admin.delete(f"{API}/admin/subunits/{unit['id']}"), 200)

    undo.append(delete_leftovers)
    return name


@pytest.mark.xfail(strict=True, reason="BUG-ORANGEHRM-005: a unit without an id or description can't be edited")
def test_organization_unit_with_only_a_name_can_be_edited(logged_in_page, api_admin, unit_name):
    root = next(u for u in get_json(api_admin, "admin/subunits")["data"] if u["level"] == 0)
    expect_status(api_admin.post(f"{API}/admin/subunits", data={
        "name": unit_name, "unitId": "", "description": "", "parentId": root["id"]}), 200)
    page = logged_in_page
    form = BasePage(page).go("admin/viewCompanyStructure")
    page.locator(".oxd-switch-input").click()
    unit = page.locator(".oxd-tree-node-content").filter(has_text=unit_name)
    unit.locator("button:has(.bi-pencil-fill)").click()
    page.wait_for_load_state("networkidle")
    expect(form.field("Name").locator("input")).to_have_value(unit_name)
    form.fill_text("Name", f"{unit_name} edited")
    with page.expect_response(lambda r: r.request.method == "PUT") as saved:
        page.get_by_role("dialog").get_by_role("button", name="Save").click()
    assert saved.value.status == 200


def test_organization_unit_can_be_added_edited_and_deleted(logged_in_page, unit_name):
    name = unit_name
    page = logged_in_page
    dialog = page.get_by_role("dialog")
    form = BasePage(page).go("admin/viewCompanyStructure")
    page.locator(".oxd-switch-input").click()
    page.get_by_role("button", name="Add").click()
    form.fill_text("Unit Id", "U1")
    form.fill_text("Name", name)
    form.field("Description").locator("textarea").fill("temporary")  # left out, editing fails: BUG-ORANGEHRM-005
    dialog.get_by_role("button", name="Save").click()
    form.verify_toast("Successfully Saved")
    unit = page.locator(".oxd-tree-node-content").filter(has_text=name)
    expect(unit).to_have_count(1)

    unit.locator("button:has(.bi-pencil-fill)").click()
    page.wait_for_load_state("networkidle")  # the stored values arrive after the dialog opens
    expect(form.field("Name").locator("input")).to_have_value(name)
    form.fill_text("Name", f"{name} edited")
    dialog.get_by_role("button", name="Save").click()
    expect(unit).to_contain_text("edited")

    unit.locator("button:has(.bi-trash-fill)").click()
    form.confirm_delete()
    expect(unit).to_have_count(0)


def test_organization_details_can_be_changed(logged_in_page):
    path, page = "admin/viewOrganizationGeneralInformation", logged_in_page
    form = BasePage(page).go(path)
    fax = form.field("Fax").locator("input")
    before = fax.input_value()

    def change(value: str) -> None:
        form.go(path)
        page.locator(".oxd-switch-input").click()
        fax.fill(value)
        form.save()

    try:
        change("555-0142")
        form.go(path)
        expect(fax).to_have_value("555-0142")
    finally:
        change(before)


def test_subscriber_can_be_added_and_deleted(logged_in_page, unique_suffix):
    name, page = f"Sub {unique_suffix}", logged_in_page
    form = BasePage(page).go("admin/saveSubscriber/1")
    page.get_by_role("button", name="Add").click()
    form.fill_text("Name", name)
    form.fill_text("Email", f"{unique_suffix}@example.com")
    page.get_by_role("dialog").get_by_role("button", name="Save").click()
    form.verify_toast("Successfully Saved")
    form.click_row_icon(name, "bi-trash")
    form.confirm_delete()
    expect(form.rows(name)).to_have_count(0)


def test_pay_grade_currency_range(logged_in_page, create, unique_suffix):
    grade = create("admin/pay-grades", name=f"Grade {unique_suffix}")
    page = logged_in_page
    form = BasePage(page).go(f"admin/payGrade/{grade['id']}")
    page.get_by_role("button", name="Add").click()
    form.select_option("Currency", "CAD - Canadian Dollar")
    form.fill_text("Minimum Salary", "5000")
    form.fill_text("Maximum Salary", "100")
    expect(form.field_error("Maximum Salary")).to_have_text("Should be higher than Minimum Salary")
    form.fill_text("Maximum Salary", "9000")
    page.get_by_role("button", name="Save").last.click()
    form.verify_toast("Successfully Saved")
    expect(form.rows("Canadian Dollar")).to_contain_text("9,000.00")


def test_locations_can_be_searched(logged_in_page):
    listing = BasePage(logged_in_page).go("admin/viewLocations")
    listing.fill_text("City", "Toronto")
    listing.click_button("Search")
    expect(listing.rows()).to_have_count(1)
    listing.click_button("Reset")
    expect(listing.rows().nth(1)).to_be_visible()


@pytest.mark.parametrize("path, labels", [
    ("admin/listMailConfiguration", ["Mail Sent As"]),
    ("admin/saveSystemUser", ["User Role", "Employee Name", "Status", "Username", "Password"]),
])
def test_settings_required_fields(logged_in_page, path, labels):
    form = BasePage(logged_in_page).go(path)
    form.click_button("Save")
    for label in labels:
        expect(form.field_error(label)).to_have_text("Required")


def test_module_can_be_switched_off_and_on(logged_in_page):
    """Buzz disappears from the menu while its module is off."""
    page = logged_in_page
    menu = page.locator(".oxd-main-menu-item").filter(has_text="Buzz")
    form = BasePage(page).go("admin/viewModules")
    switch = page.locator(".oxd-switch-input").last  # Buzz is the last module listed
    expect(menu).to_have_count(1)
    try:
        switch.click()
        form.save()
        form.go("admin/viewModules")
        expect(menu).to_have_count(0)
    finally:
        form.go("admin/viewModules")
        if menu.count() == 0:
            switch.click()
            form.save()
    form.go("admin/viewModules")
    expect(menu).to_have_count(1)


def test_language_settings_are_saved(logged_in_page):
    """Saved without changes, because the language applies to everyone."""
    BasePage(logged_in_page).go("admin/localization").save()


def test_optional_employee_fields_can_be_switched_on(logged_in_page, hire):
    """The military service field appears on the profile only while deprecated fields are shown."""
    page, person = logged_in_page, hire()
    form = BasePage(page)
    military = page.get_by_text("Military Service", exact=True)

    def switch() -> None:
        form.go("pim/configurePim")
        page.locator(".oxd-switch-input").first.click()
        form.save()

    form.go(f"pim/viewPersonalDetails/empNumber/{person.number}")
    before = military.count()
    switch()
    try:
        form.go(f"pim/viewPersonalDetails/empNumber/{person.number}")
        expect(military).to_have_count(1 - before)
    finally:
        switch()


def test_branding_rejects_an_invalid_color(logged_in_page):
    """Publishing a theme isn't tested, because it changes every screen for everyone."""
    form = BasePage(logged_in_page).go("admin/addTheme")
    form.field("Primary Color").locator(".oxd-color-input-preview, .oxd-color-input").first.click()
    box = logged_in_page.locator(".oxd-color-picker input[type=text], .oxd-color-picker .oxd-input").first
    box.fill("zzz")
    expect(logged_in_page.get_by_text("Invalid")).to_be_visible()


def test_ldap_required_fields(logged_in_page):
    """Nothing is saved: the form is submitted incomplete."""
    form = BasePage(logged_in_page).go("admin/ldapConfiguration")
    logged_in_page.locator(".oxd-switch-input").first.click()
    form.click_button("Save")
    for label in ("Distinguished Name", "Password", "Base Distinguished Name"):
        expect(form.field_error(label)).to_have_text("Required")
