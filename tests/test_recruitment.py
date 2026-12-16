"""Recruitment e2e: candidate search/filter, add candidate, validation and Cancel.

Search, validation and Cancel are read-only and run against any target. Saving a candidate
writes data, so it is local-only and the candidate is deleted through the API in teardown.
"""

from __future__ import annotations

import logging
import re

import pytest
from playwright.sync_api import expect

from pages.recruitment_page import RecruitmentPage
from utils.api_client import API, get_json
from utils.screenshot_helper import take_requirement_screenshot

logger = logging.getLogger(__name__)


@pytest.mark.e2e
@pytest.mark.regression
def test_candidate_search_with_no_match_then_reset(logged_in_page, unique_suffix):
    """TC-REC-003: filtering to nothing says so, and Reset restores the unfiltered form (REQ-6.1)."""
    rec = RecruitmentPage(logged_in_page)
    rec.open_candidates()
    # Candidate Name is an autocomplete (free text is ignored), so filter on Keywords instead.
    rec.field("Keywords").locator("input").fill(f"zz{unique_suffix}")
    rec.click_button("Search")

    expect(logged_in_page.get_by_text("No Records Found").first).to_be_visible()
    take_requirement_screenshot(logged_in_page, "REQ-6.1", "TC-REC-003", "candidate_search_no_match")

    rec.click_button("Reset")
    expect(rec.field("Keywords").locator("input")).to_have_value("")


@pytest.mark.e2e
@pytest.mark.regression
def test_invalid_filter_date_is_rejected(logged_in_page):
    """TC-VAL-002: a malformed date is flagged instead of being sent as a filter (REQ-8.2)."""
    rec = RecruitmentPage(logged_in_page)
    rec.open_candidates()

    logged_in_page.get_by_role("textbox", name="From").fill("not-a-date")
    rec.field("Keywords").locator("input").click()  # blur to trigger validation

    # The format in the message follows the site's localization setting, which anyone can change on the demo.
    expect(logged_in_page.get_by_text(re.compile(r"Should be a valid date in .+ format")).first).to_be_visible()
    take_requirement_screenshot(logged_in_page, "REQ-8.2", "TC-VAL-002", "invalid_date_validation")


@pytest.mark.e2e
@pytest.mark.regression
def test_add_candidate_invalid_email_is_rejected(logged_in_page):
    """TC-VAL-003: a malformed email is flagged and the candidate is not saved (REQ-8.2)."""
    rec = RecruitmentPage(logged_in_page)
    rec.open_add_candidate()
    rec.fill_candidate("E2e", "Invalid", "not-an-email")

    expect(logged_in_page.get_by_text("Expected format: admin@example.com")).to_be_visible()
    rec.click_button("Save")
    rec.verify_heading("Add Candidate")  # still on the form: nothing was saved
    take_requirement_screenshot(logged_in_page, "REQ-8.2", "TC-VAL-003", "invalid_email_validation")


@pytest.mark.e2e
@pytest.mark.regression
def test_cancel_add_candidate_returns_to_list_without_saving(logged_in_page):
    """TC-UI-003: Cancel abandons the form and goes back to the candidate list (REQ-9.2)."""
    rec = RecruitmentPage(logged_in_page)
    rec.open_add_candidate()
    rec.fill_candidate("E2e", "Cancelled", "cancelled@example.com")

    rec.click_button("Cancel")

    rec.verify_heading("Candidates")
    expect(logged_in_page).to_have_url(re.compile(r"^(?!.*addCandidate)"))
    take_requirement_screenshot(logged_in_page, "REQ-9.2", "TC-UI-003", "cancel_button")


@pytest.fixture
def candidate_cleanup(api_admin, local_only):
    """Last names of candidates a test creates; those candidates are deleted afterwards."""
    last_names: list[str] = []
    yield last_names
    if not last_names:
        return
    rows = get_json(api_admin, "recruitment/candidates", limit=100)["data"]
    ids = [r["id"] for r in rows if r.get("lastName") in last_names]
    resp = api_admin.fetch(f"{API}/recruitment/candidates", method="DELETE", data={"ids": ids})
    if ids and resp.status not in (200, 404):
        logger.warning("cleanup of candidates %s returned HTTP %s", ids, resp.status)


@pytest.mark.e2e
@pytest.mark.regression
def test_add_candidate_saves_the_record(logged_in_page, candidate_cleanup, unique_suffix):
    """TC-REC-004: a candidate saved through the form shows up in the candidate list (REQ-6.2)."""
    last = f"E2e{unique_suffix}"
    candidate_cleanup.append(last)
    rec = RecruitmentPage(logged_in_page)
    rec.open_add_candidate()
    rec.fill_candidate("Cand", last, f"{unique_suffix}@example.com")

    rec.click_button("Save")
    rec.verify_saved_toast()

    rec.open_candidates()
    rec.field("Candidate Name").locator("input").fill(last)
    rec.click_button("Search")
    expect(rec.result_rows.filter(has_text=last).first).to_be_visible()
    take_requirement_screenshot(logged_in_page, "REQ-6.2", "TC-REC-004", "candidate_saved")
