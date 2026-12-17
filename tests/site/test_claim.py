"""Claim: submitting expenses and deciding on them."""

from __future__ import annotations

from datetime import date

import pytest
from playwright.sync_api import Page, expect

from pages.base_page import BasePage
from tests.site.conftest import Person

pytestmark = [pytest.mark.e2e, pytest.mark.regression]


@pytest.fixture
def claim_types(create, unique_suffix) -> tuple[str, str]:
    """A temporary (event, expense type)."""
    event = create("claim/events", name=f"Event {unique_suffix}", description="", status=True)
    expense = create("claim/expenses/types", name=f"Expense {unique_suffix}", description="", status=True)
    return event["name"], expense["name"]


def _create_claim(page: Page, event: str) -> BasePage:
    claim = BasePage(page).go("claim/submitClaim")
    claim.select_option("Event", event)
    claim.select_option("Currency", "Canadian Dollar")
    claim.click_button("Create")
    page.wait_for_url("**/claim/submitClaim/id/*")
    return claim


def _add_expense(claim: BasePage, expense: str, amount: str) -> None:
    claim.page.get_by_role("button", name="Add").first.click()
    claim.select_option("Expense Type", expense)
    claim.set_date("Date", date.today())
    claim.fill_text("Amount", amount)
    claim.page.get_by_role("dialog").get_by_role("button", name="Save").click()
    claim.verify_toast("Successfully Saved")


def _submit_claim(page: Page, claim_types: tuple[str, str]) -> None:
    claim = _create_claim(page, claim_types[0])
    _add_expense(claim, claim_types[1], "120.50")
    claim.page.get_by_role("button", name="Submit", exact=True).click()
    claim.verify_toast("Successfully Saved")


def _my_claim(page: Page, event: str):
    return BasePage(page).go("claim/viewClaim").rows(event)


@pytest.mark.parametrize("decision, status", [("Approve", "Approved"), ("Reject", "Rejected")])
@pytest.mark.supervisor
def test_supervisor_decides_on_a_claim(hire, sign_in, claim_types, decision, status):
    boss = hire(login=True)
    employee = hire(login=True, supervisor=boss)
    own = sign_in(employee)
    _submit_claim(own, claim_types)
    expect(_my_claim(own, claim_types[0])).to_contain_text("Submitted")
    expect(_my_claim(own, claim_types[0])).to_contain_text("120.50")

    other = sign_in(boss)
    claims = BasePage(other).go("claim/viewAssignClaim")
    claims.rows(claim_types[0]).get_by_role("button", name="View Details").click()
    other.wait_for_url("**/claim/assignClaim/id/*")
    claims.click_button(decision)
    claims.verify_toast("Success")

    expect(_my_claim(own, claim_types[0])).to_contain_text(status)


@pytest.mark.employee
def test_employee_can_cancel_a_claim(hire, sign_in, claim_types):
    page = sign_in(hire(login=True))
    claim = _create_claim(page, claim_types[0])
    page.get_by_role("button", name="Cancel", exact=True).click()
    claim.verify_toast("Success")
    expect(_my_claim(page, claim_types[0])).to_contain_text("Cancelled")


@pytest.mark.employee
def test_expense_can_be_edited_and_deleted(hire, sign_in, claim_types):
    page = sign_in(hire(login=True))
    claim = _create_claim(page, claim_types[0])
    _add_expense(claim, claim_types[1], "10.00")
    claim.edit_row(claim_types[1])
    claim.fill_text("Amount", "20.00")
    page.get_by_role("dialog").get_by_role("button", name="Save").click()
    expect(claim.rows(claim_types[1])).to_contain_text("20.00")
    claim.click_row_icon(claim_types[1], "bi-trash")
    claim.confirm_delete()
    expect(claim.rows(claim_types[1])).to_have_count(0)


def test_admin_can_assign_a_claim(logged_in_page, hire, claim_types):
    employee: Person = hire()
    claim = BasePage(logged_in_page).go("claim/assignClaim")
    claim.pick_suggestion("Employee Name", employee.first)
    claim.select_option("Event", claim_types[0])
    claim.select_option("Currency", "Canadian Dollar")
    claim.click_button("Create")
    logged_in_page.wait_for_url("**/claim/assignClaim/id/*")
    _add_expense(claim, claim_types[1], "75.00")
    logged_in_page.get_by_role("button", name="Submit", exact=True).click()
    claim.verify_toast("Success")

    claims = BasePage(logged_in_page).go("claim/viewAssignClaim")
    claims.select_option("Event Name", claim_types[0])
    claims.click_button("Search")
    expect(claims.rows(employee.first)).to_contain_text("75.00")


@pytest.mark.parametrize("path, labels", [
    ("claim/submitClaim", ["Event", "Currency"]),
    ("claim/assignClaim", ["Employee Name", "Event", "Currency"]),
])
def test_claim_required_fields(logged_in_page, path, labels):
    form = BasePage(logged_in_page).go(path)
    form.click_button("Create")
    for label in labels:
        expect(form.field_error(label)).to_have_text("Required")


@pytest.mark.employee
def test_expense_amount_must_be_a_number(hire, sign_in, claim_types):
    page = sign_in(hire(login=True))
    claim = _create_claim(page, claim_types[0])
    page.get_by_role("button", name="Add").first.click()
    claim.fill_text("Amount", "ten")
    expect(claim.field_error("Amount")).to_contain_text("Should be a valid number")
