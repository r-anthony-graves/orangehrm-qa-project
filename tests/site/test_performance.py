"""Performance: a full review between three people, and performance trackers."""

from __future__ import annotations

from datetime import date, timedelta

import pytest
from playwright.sync_api import Page, expect

from pages.base_page import BasePage
from tests.site.conftest import Person
from utils.api_client import API, expect_status

pytestmark = [pytest.mark.e2e, pytest.mark.regression]


def _evaluate(page: Page, rating: str, comment: str) -> None:
    """Fill in every rating and comment the signed-in person is allowed to enter."""
    page.wait_for_load_state("networkidle")
    for box in page.locator(".orangehrm-evaluation-grid input:not([disabled])").all():
        box.fill(rating)
    for box in page.locator(".orangehrm-evaluation-grid textarea:not([disabled])").all():
        box.fill(comment)


def _complete(page: Page) -> None:
    page.get_by_role("button", name="Complete").click()
    page.get_by_role("button", name="Ok", exact=True).click()
    BasePage(page).verify_toast("Successfully")


@pytest.mark.supervisor
def test_performance_review_from_start_to_finish(logged_in_page, api_admin, create, hire, sign_in, unique_suffix):
    """Admin starts a review, the employee rates themselves, and the supervisor rates and closes it."""
    title = create("admin/job-titles", title=f"Job {unique_suffix}", description="", note="")
    create("performance/kpis", title=f"KPI {unique_suffix}", jobTitleId=title["id"], minRating=1, maxRating=10,
           isDefault=False)
    boss = hire(login=True)
    employee = hire(login=True, supervisor=boss)
    expect_status(api_admin.put(f"{API}/pim/employees/{employee.number}/job-details",
                                data={"jobTitleId": title["id"]}), 200)
    today = date.today()

    form = BasePage(logged_in_page).go("performance/saveReview")
    form.pick_suggestion("Employee Name", employee.first)
    form.pick_suggestion("Supervisor Reviewer", boss.first)
    form.set_date("Review Period Start Date", today - timedelta(days=90))
    form.set_date("Review Period End Date", today)
    form.set_date("Due Date", today + timedelta(days=7))
    form.click_button("Activate")
    form.verify_toast("Successfully")

    own = sign_in(employee)
    reviews = BasePage(own).go("performance/myPerformanceReview")
    expect(reviews.rows(title["title"])).to_contain_text("Activated")
    reviews.rows(title["title"]).locator("button").last.click()
    own.wait_for_url("**/performance/reviewEvaluate/id/*")
    _evaluate(own, "8", "self rating")
    _complete(own)

    other = sign_in(boss)
    reviews = BasePage(other).go("performance/searchEvaluatePerformanceReview")
    reviews.rows(employee.first).locator("button").last.click()
    other.wait_for_url("**/performance/reviewEvaluateByAdmin/*")  # the same screen the admin uses
    _evaluate(other, "7", "supervisor rating")
    # These labels aren't linked to their inputs, so the fields are found by their place in the form.
    final = other.locator(".orangehrm-performance-review-grid").last
    final.locator("input").first.fill(today.isoformat())
    final.get_by_text("Date of Completion").click()  # closes the date picker
    final.locator("input").nth(1).fill("7.5")
    final.locator("textarea").fill("agreed")
    _complete(other)

    manage = BasePage(logged_in_page).go("performance/searchPerformanceReview")
    manage.pick_suggestion("Employee Name", employee.first)
    manage.click_button("Search")
    expect(manage.rows(employee.first)).to_contain_text("Completed")

    reviews = BasePage(own).go("performance/myPerformanceReview")
    expect(reviews.rows(title["title"])).to_contain_text("Completed")


def test_review_required_fields(logged_in_page):
    form = BasePage(logged_in_page).go("performance/saveReview")
    form.click_button("Activate")
    for label in ("Employee Name", "Supervisor Reviewer", "Review Period Start Date",
                  "Review Period End Date", "Due Date"):
        expect(form.field_error(label)).to_have_text("Required")


def test_review_needs_a_supervisor_relationship(logged_in_page, hire):
    """Someone who isn't the employee's supervisor can't be chosen as the reviewer."""
    employee, stranger = hire(), hire()
    form = BasePage(logged_in_page).go("performance/saveReview")
    form.pick_suggestion("Employee Name", employee.first)
    form.field("Supervisor Reviewer").locator("input").press_sequentially(stranger.first, delay=30)
    expect(logged_in_page.get_by_text("No Records Found")).to_be_visible()


@pytest.mark.supervisor
def test_tracker_is_created_logged_and_read_by_the_employee(logged_in_page, hire, sign_in, unique_suffix):
    tracker, boss = f"Tracker {unique_suffix}", hire(login=True)
    employee = hire(login=True, supervisor=boss)
    form = BasePage(logged_in_page).go("performance/addPerformanceTracker")
    form.fill_text("Tracker Name", tracker)
    form.pick_suggestion("Employee Name", employee.first)
    form.pick_suggestion("Reviewers", boss.first)
    form.save()

    other = sign_in(boss)
    trackers = BasePage(other).go("performance/viewEmployeePerformanceTrackerList")
    trackers.rows(tracker).get_by_role("button", name="View").click()
    other.wait_for_url("**/performance/addPerformanceTrackerLog/trackId/*")
    other.get_by_role("button", name="Add Log").click()
    trackers.fill_text("Log", f"Log {unique_suffix}")
    other.get_by_role("button", name="Positive").click()
    trackers.field("Comment").locator("textarea").fill("good progress")
    trackers.save()

    own = sign_in(employee)
    mine = BasePage(own).go("performance/viewMyPerformanceTrackerList")
    mine.rows(tracker).get_by_role("button", name="View").click()
    expect(own.get_by_text(f"Log {unique_suffix}")).to_be_visible()
    expect(own.get_by_text("good progress")).to_be_visible()


def test_tracker_required_fields(logged_in_page):
    form = BasePage(logged_in_page).go("performance/addPerformanceTracker")
    form.click_button("Save")
    for label in ("Tracker Name", "Employee Name", "Reviewers"):
        expect(form.field_error(label)).to_have_text("Required")


def _open_evaluation(page: Page, employee: Person) -> BasePage:
    reviews = BasePage(page).go("performance/searchEvaluatePerformanceReview")
    reviews.rows(employee.first).locator("button").last.click()
    page.wait_for_url("**/performance/reviewEvaluateByAdmin/*")
    page.wait_for_load_state("networkidle")
    return reviews


@pytest.mark.specialist
def test_reviewer_sees_only_their_own_reviews(sign_in, active_review):
    page = sign_in(active_review.reviewer)
    reviews = BasePage(page).go("performance/searchEvaluatePerformanceReview")
    expect(reviews.rows()).to_have_count(1)
    expect(reviews.rows(active_review.employee.first)).to_contain_text("Activated")

    for screen in ("reviewEvaluateByAdmin", "reviewEvaluate/id"):
        reviews.go(f"performance/{screen}/{active_review.other_id}")
        expect(page.get_by_text("Credential Required")).to_be_visible()


@pytest.mark.specialist
def test_reviewer_saves_a_draft_within_the_rating_limits(sign_in, active_review):
    page = sign_in(active_review.reviewer)
    reviews = _open_evaluation(page, active_review.employee)
    _evaluate(page, "11", "draft comment")
    expect(page.get_by_text("Rating should be less than or equal to 10")).to_be_visible()
    _evaluate(page, "7", "draft comment")
    reviews.save()

    reviews.go("performance/searchEvaluatePerformanceReview")
    expect(reviews.rows(active_review.employee.first)).to_contain_text("In Progress")
    _open_evaluation(page, active_review.employee)
    grid = page.locator(".orangehrm-evaluation-grid")
    expect(grid.locator("input:not([disabled])").first).to_have_value("7.00")
    expect(grid.locator("textarea:not([disabled])").first).to_have_value("draft comment")


@pytest.mark.specialist
def test_review_cannot_be_completed_without_a_final_rating(sign_in, active_review):
    page = sign_in(active_review.reviewer)
    reviews = _open_evaluation(page, active_review.employee)
    _evaluate(page, "7", "rated")
    page.get_by_role("button", name="Complete").click()
    final = page.locator(".orangehrm-performance-review-grid").last
    expect(final.locator(".oxd-input-field-error-message")).to_have_text(["Required"] * 3)

    reviews.go("performance/searchEvaluatePerformanceReview")
    expect(reviews.rows(active_review.employee.first)).to_contain_text("Activated")
