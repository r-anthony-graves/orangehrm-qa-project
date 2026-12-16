"""Recruitment: vacancies, the hiring process and public applications."""

from __future__ import annotations

from datetime import date, timedelta

import pytest
from playwright.sync_api import Page, expect

from pages.base_page import BasePage
from tests.site.conftest import remove
from utils.api_client import get_json

pytestmark = [pytest.mark.e2e, pytest.mark.regression]


def _delete_hired(api, first: str) -> None:
    for employee in get_json(api, "pim/employees", nameOrId=first)["data"]:
        remove(api, "pim/employees", employee["empNumber"])


@pytest.fixture
def vacancy(api_admin, create, hire, unique_suffix) -> dict:
    title = get_json(api_admin, "admin/job-titles", limit=1)["data"][0]
    return create("recruitment/vacancies", name=f"Vacancy {unique_suffix}", jobTitleId=title["id"],
                  employeeId=hire().number, numOfPositions=1, description="temporary", status=True, isPublished=True)


@pytest.fixture
def candidate(create, vacancy, unique_suffix) -> dict:
    return create("recruitment/candidates", firstName=f"Cand{unique_suffix}", middleName="", lastName="Idate",
                  email=f"{unique_suffix}@example.com", contactNumber="", vacancyId=vacancy["id"], keywords="",
                  comment="", dateOfApplication=date.today().isoformat(), consentToKeepData=False)


def _step(page: Page, button: str, status: str) -> None:
    """Take one step of the hiring process and check the status it leads to."""
    page.get_by_role("button", name=button, exact=True).click()
    page.wait_for_url("**/recruitment/changeCandidateVacancyStatus*")
    BasePage(page).save()
    expect(page.get_by_text(f"Status: {status}")).to_be_visible()


def _schedule_interview(page: Page, interviewer: str) -> None:
    form = BasePage(page)
    page.get_by_role("button", name="Schedule Interview", exact=True).click()
    page.wait_for_url("**/recruitment/changeCandidateVacancyStatus*")
    form.fill_text("Interview Title", "First interview")
    form.pick_suggestion("Interviewer", interviewer)
    form.set_date("Date", date.today() + timedelta(days=1))
    form.save()
    expect(page.get_by_text("Status: Interview Scheduled")).to_be_visible()


def test_candidate_goes_from_application_to_hired(logged_in_page, api_admin, candidate, hire, undo):
    page = logged_in_page
    undo.append(lambda: _delete_hired(api_admin, candidate["firstName"]))
    BasePage(page).go(f"recruitment/addCandidate/{candidate['id']}")
    _step(page, "Shortlist", "Shortlisted")
    _schedule_interview(page, hire().first)
    _step(page, "Mark Interview Passed", "Interview Passed")
    _step(page, "Offer Job", "Job Offered")
    _step(page, "Hire", "Hired")

    employees = get_json(api_admin, "pim/employees", nameOrId=candidate["firstName"])["data"]
    assert [e["lastName"] for e in employees] == ["Idate"], "hiring didn't create an employee"


@pytest.mark.parametrize("steps, button, status", [
    ([], "Reject", "Rejected"),
    ([("Shortlist", "Shortlisted"), "interview"], "Mark Interview Failed", "Interview Failed"),
    ([("Shortlist", "Shortlisted"), "interview", ("Mark Interview Passed", "Interview Passed"),
      ("Offer Job", "Job Offered")], "Offer Declined", "Offer Declined"),
], ids=["rejected", "failed-interview", "declined-offer"])
def test_candidate_can_leave_the_process(logged_in_page, candidate, hire, steps, button, status):
    page = logged_in_page
    BasePage(page).go(f"recruitment/addCandidate/{candidate['id']}")
    for step in steps:
        if step == "interview":
            _schedule_interview(page, hire().first)
        else:
            _step(page, *step)
    _step(page, button, status)


def test_candidate_details_can_be_edited(logged_in_page, candidate):
    path = f"recruitment/addCandidate/{candidate['id']}"
    form = BasePage(logged_in_page).go(path)
    logged_in_page.locator(".oxd-switch-input").click()
    form.fill_text("Contact Number", "5550123")
    form.save()
    form.go(path)
    expect(form.field("Contact Number").locator("input")).to_have_value("5550123")


def test_candidate_can_be_found_and_deleted(logged_in_page, candidate, vacancy):
    listing = BasePage(logged_in_page).go("recruitment/viewCandidates")
    listing.select_option("Vacancy", vacancy["name"])
    listing.click_button("Search")
    expect(listing.rows()).to_have_count(1)
    listing.click_row_icon(candidate["firstName"], "bi-trash")
    listing.confirm_delete()
    listing.verify_no_records()


def test_vacancy_can_be_added_edited_and_deleted(logged_in_page, api_admin, hire, undo, unique_suffix):
    name = f"Vacancy {unique_suffix}"
    undo.append(lambda: [remove(api_admin, "recruitment/vacancies", v["id"]) for v in
                         get_json(api_admin, "recruitment/vacancies", limit=0)["data"] if name in v["name"]])
    form = BasePage(logged_in_page).go("recruitment/addJobVacancy")
    form.fill_text("Vacancy Name", name)
    form.select_option("Job Title")
    form.pick_suggestion("Hiring Manager", hire().first)
    form.click_button("Save")  # moves on at once, so the success message may not be seen

    logged_in_page.wait_for_url("**/recruitment/addJobVacancy/*")
    logged_in_page.wait_for_load_state("networkidle")
    expect(form.field("Vacancy Name").locator("input")).to_have_value(name)
    form.fill_text("Number of Positions", "3")
    form.save()

    listing = BasePage(logged_in_page).go("recruitment/viewJobVacancy")
    listing.click_row_icon(name, "bi-trash")
    listing.confirm_delete()
    expect(listing.rows(name)).to_have_count(0)


def test_vacancy_required_fields(logged_in_page):
    form = BasePage(logged_in_page).go("recruitment/addJobVacancy")
    form.click_button("Save")
    for label in ("Vacancy Name", "Job Title", "Hiring Manager"):
        expect(form.field_error(label)).to_have_text("Required")


def test_anyone_can_apply_for_a_published_vacancy(page, api_admin, vacancy, undo, tmp_path, unique_suffix):
    """The public job page works without signing in, and the application reaches Recruitment."""
    def applications() -> list[dict]:
        return get_json(api_admin, "recruitment/candidates", vacancyId=vacancy["id"])["data"]

    undo.append(lambda: [remove(api_admin, "recruitment/candidates", c["id"]) for c in applications()])
    resume = tmp_path / "resume.txt"
    resume.write_text("resume", encoding="utf-8")
    BasePage(page).go("recruitmentApply/jobs.html")
    expect(page.get_by_text(vacancy["name"])).to_be_visible()

    form = BasePage(page).go(f"recruitmentApply/applyVacancy/id/{vacancy['id']}")
    page.get_by_placeholder("First Name").fill(f"Public{unique_suffix}")
    page.get_by_placeholder("Last Name").fill("Applicant")
    form.fill_text("Email", f"{unique_suffix}@example.com")
    page.locator("input[type=file]").set_input_files(resume)
    page.get_by_role("button", name="Submit").click()

    expect(page.get_by_text("Application Received")).to_be_visible()
    assert [c["firstName"] for c in applications()] == [f"Public{unique_suffix}"]
