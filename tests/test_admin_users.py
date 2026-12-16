"""Admin > Users e2e: search/filter, create, and password validation (REQ-4.1 to REQ-4.3).

Search and validation tests are read-only and run against any target, including the public
demo. Creating a user writes data, so it is local-only and removes the user in teardown.
"""

from __future__ import annotations

import logging

import pytest
from playwright.sync_api import expect

from pages.admin_page import AdminPage
from utils.api_client import API, expect_status, get_json
from utils.screenshot_helper import take_requirement_screenshot

logger = logging.getLogger(__name__)


@pytest.mark.e2e
@pytest.mark.regression
def test_search_system_users_by_username(logged_in_page, mock_data):
    """TC-ADMIN-004: filtering by username returns the matching user (REQ-4.1)."""
    admin = AdminPage(logged_in_page)
    admin.open_users()

    admin.search_username(mock_data["users"]["valid_admin"]["username"])

    admin.verify_user_listed(mock_data["users"]["valid_admin"]["username"])
    take_requirement_screenshot(logged_in_page, "REQ-4.1", "TC-ADMIN-004", "search_system_user")


@pytest.mark.e2e
@pytest.mark.regression
def test_search_with_no_match_shows_no_records(logged_in_page, unique_suffix):
    """TC-ADMIN-004: a username nobody has must say so instead of showing stale rows (REQ-4.1)."""
    admin = AdminPage(logged_in_page)
    admin.open_users()

    admin.search_username(f"nobody-{unique_suffix}")

    admin.verify_no_records()
    expect(admin.result_rows).to_have_count(0)


@pytest.mark.e2e
@pytest.mark.regression
def test_reset_clears_the_user_search(logged_in_page, mock_data):
    """TC-UI-004: Reset must clear the filter and restore the full list (REQ-9.2)."""
    admin = AdminPage(logged_in_page)
    admin.open_users()
    admin.search_username(f"nobody-{mock_data["users"]["valid_admin"]["username"]}")
    admin.verify_no_records()

    admin.reset_search()

    expect(admin.field("Username").locator("input")).to_have_value("")
    expect(admin.result_rows.first).to_be_visible()


@pytest.mark.e2e
@pytest.mark.regression
def test_add_user_password_mismatch_is_rejected(logged_in_page, mock_data):
    """TC-ADMIN-007: mismatched passwords must be rejected, not silently accepted (REQ-4.3)."""
    admin = AdminPage(logged_in_page)
    admin.open_add_user()
    admin.fill_passwords("Valid-Pass1!", "Different-Pass2!")

    expect(logged_in_page.get_by_text("Passwords do not match")).to_be_visible()
    admin.click_button("Save")
    # Still on the form: the invalid submission created nothing.
    admin.verify_heading("Add User")
    take_requirement_screenshot(logged_in_page, "REQ-4.3", "TC-ADMIN-007", "password_mismatch")


@pytest.fixture
def created_user_ids(api_admin, local_only):
    """Ids of system users created by a test; deleted afterwards even if the test fails."""
    ids: list[int] = []
    yield ids
    if ids:
        resp = api_admin.fetch(f"{API}/admin/users", method="DELETE", data={"ids": ids})
        if resp.status not in (200, 404):
            logger.warning("cleanup of users %s returned HTTP %s", ids, resp.status)


@pytest.mark.e2e
@pytest.mark.regression
def test_create_system_user_then_find_it(logged_in_page, api_admin, created_user_ids, unique_suffix):
    """TC-ADMIN-006: a user created through the form is saved and can be found (REQ-4.2)."""
    employee = get_json(api_admin, "pim/employees", limit=1)["data"][0]
    employee_name = employee["firstName"]
    username = f"e2e.{unique_suffix}"
    password = f"E2e-{unique_suffix}-Pw1!"
    admin = AdminPage(logged_in_page)
    admin.open_add_user()

    admin.select_option("User Role", "ESS")
    admin.pick_employee(employee_name)
    admin.select_option("Status", "Enabled")
    admin.fill_text("Username", username)
    admin.fill_passwords(password, password)
    admin.click_button("Save")

    admin.verify_heading("User Management")
    users = expect_status(api_admin.get(f"{API}/admin/users", params={"username": username}), 200).json()["data"]
    assert [u["userName"] for u in users] == [username], "the saved user is missing from the API"
    created_user_ids.append(users[0]["id"])
    admin.search_username(username)
    admin.verify_user_listed(username)
    take_requirement_screenshot(logged_in_page, "REQ-4.2", "TC-ADMIN-006", "system_user_created")
