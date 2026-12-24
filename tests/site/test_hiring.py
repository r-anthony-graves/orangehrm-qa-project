"""Recruitment: vacancies, the hiring process and public applications."""

from __future__ import annotations

import re
from datetime import date, timedelta

import pytest
from playwright.sync_api import Page, expect

from pages.base_page import BasePage
from tests.site.conftest import remove
from utils.api_client import get_json
from utils.settle import settle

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


PROFILE = re.compile(r"/recruitment/addCandidate/\d+$")


def _step(page: Page, button: str, status: str) -> None:
    """Take one step of the hiring process and check the status it leads to."""
    page.get_by_role("button", name=button, exact=True).click()
    page.wait_for_url("**/recruitment/changeCandidateVacancyStatus*")
    BasePage(page).save()
    page.wait_for_url(PROFILE)  # back to the profile: a page load, slow under load
    expect(page.get_by_text(f"Status: {status}")).to_be_visible()


def _schedule_interview(page: Page, interviewer: str) -> None:
    form = BasePage(page)
    page.get_by_role("button", name="Schedule Interview", exact=True).click()
    page.wait_for_url("**/recruitment/changeCandidateVacancyStatus*")
    form.fill_text("Interview Title", "First interview")
    form.pick_suggestion("Interviewer", interviewer)
    form.set_date("Date", date.today() + timedelta(days=1))
    form.save()
    page.wait_for_url(PROFILE)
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
    settle(logged_in_page)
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


def _candidate_path(candidate: dict) -> str:
    return f"recruitment/addCandidate/{candidate['id']}"


@pytest.mark.specialist
def test_hiring_manager_and_interviewer_fill_a_vacancy(sign_in, api_admin, hiring_team, undo):
    """Two people take a candidate from application to hired, without an administrator."""
    candidate = hiring_team.candidate
    undo.append(lambda: _delete_hired(api_admin, candidate["firstName"]))
    manager = sign_in(hiring_team.manager)
    BasePage(manager).go(_candidate_path(candidate))
    _step(manager, "Shortlist", "Shortlisted")
    _schedule_interview(manager, hiring_team.interviewer.first)

    interviewer = sign_in(hiring_team.interviewer)
    BasePage(interviewer).go(_candidate_path(candidate))
    _step(interviewer, "Mark Interview Passed", "Interview Passed")

    BasePage(manager).go(_candidate_path(candidate))
    _step(manager, "Offer Job", "Job Offered")
    _step(manager, "Hire", "Hired")
    employees = get_json(api_admin, "pim/employees", nameOrId=candidate["firstName"])["data"]
    assert [e["lastName"] for e in employees] == ["Idate"], "hiring didn't create an employee"


@pytest.mark.specialist
def test_hiring_manager_sees_only_their_own_candidates(sign_in, hiring_team):
    page = sign_in(hiring_team.manager)
    listing = BasePage(page).go("recruitment/viewCandidates")
    expect(listing.rows()).to_have_count(2)
    for candidate in (hiring_team.candidate, hiring_team.second):
        expect(listing.rows(candidate["firstName"])).to_have_count(1)

    listing.go(_candidate_path(hiring_team.outsider))
    expect(page.get_by_text("Credential Required")).to_be_visible()


@pytest.mark.specialist
def test_hiring_manager_adds_and_deletes_a_candidate(sign_in, api_admin, hiring_team, undo, unique_suffix):
    first = f"Added{unique_suffix}"

    def saved() -> list[dict]:
        return [c for c in get_json(api_admin, "recruitment/candidates", limit=0)["data"] if c["firstName"] == first]

    undo.append(lambda: [remove(api_admin, "recruitment/candidates", c["id"]) for c in saved()])
    page = sign_in(hiring_team.manager)
    form = BasePage(page).go("recruitment/addCandidate")
    form.field("Vacancy").locator(".oxd-select-text").click()
    expect(page.get_by_role("option")).to_have_text(["-- Select --", hiring_team.vacancy])  # only their own
    page.get_by_role("option", name=hiring_team.vacancy).click()
    page.get_by_placeholder("First Name").fill(first)
    page.get_by_placeholder("Last Name").fill("Idate")
    form.fill_text("Email", f"{first}@example.com")
    form.click_button("Save")
    page.wait_for_url(PROFILE)  # the new profile: a page load, slow under load
    expect(page.get_by_text("Status: Application Initiated")).to_be_visible()
    assert len(saved()) == 1

    listing = form.go("recruitment/viewCandidates")
    expect(listing.rows(first)).to_contain_text(hiring_team.vacancy)
    listing.click_row_icon(first, "bi-trash")
    listing.confirm_delete()
    expect(listing.rows(first)).to_have_count(0)
    assert saved() == []


@pytest.mark.specialist
def test_interviewer_sees_only_the_candidates_they_interview(sign_in, interview):
    """Another candidate for the same vacancy stays hidden until this person is asked to interview them."""
    page = sign_in(interview.interviewer)
    listing = BasePage(page).go("recruitment/viewCandidates")
    expect(listing.rows()).to_have_count(1)
    expect(listing.rows(interview.candidate["firstName"])).to_have_count(1)
    expect(page.get_by_role("button", name="Add")).to_have_count(0)
    expect(listing.rows().locator("button:has(.bi-trash)")).to_have_count(0)

    listing.go(_candidate_path(interview.second))
    expect(page.get_by_text("Credential Required")).to_be_visible()


@pytest.mark.specialist
def test_interviewer_decides_only_on_the_interview(sign_in, interview):
    """The interviewer can fail the interview. Rejecting the candidate is left to the hiring manager."""
    page = sign_in(interview.interviewer)
    BasePage(page).go(_candidate_path(interview.candidate))
    expect(page.get_by_role("button", name="Mark Interview Passed")).to_be_visible()
    expect(page.get_by_role("button", name="Reject", exact=True)).to_have_count(0)
    _step(page, "Mark Interview Failed", "Interview Failed")

    manager = sign_in(interview.manager)
    BasePage(manager).go(_candidate_path(interview.candidate))
    expect(manager.get_by_role("button", name="Offer Job")).to_have_count(0)
    _step(manager, "Reject", "Rejected")


@pytest.mark.specialist
def test_interview_notes_reach_the_hiring_manager(sign_in, interview, tmp_path):
    notes = tmp_path / "notes.txt"
    notes.write_text("interview notes", encoding="utf-8")
    page = sign_in(interview.interviewer)
    BasePage(page).go(_candidate_path(interview.candidate))
    page.locator("button:has(.bi-paperclip)").click()
    page.wait_for_url("**/recruitment/interviewAttachments/*")
    attachments = BasePage(page)
    attachments.click_button("Add")
    page.locator("input[type=file]").set_input_files(notes)
    attachments.save()
    expect(attachments.rows(notes.name)).to_have_count(1)

    manager = BasePage(sign_in(interview.manager)).go(re.split(r"/web/(?:index\.php/)?", page.url)[1])  # PHP keeps index.php in the address, OrangeHRM-Python drops it
    expect(manager.rows(notes.name)).to_have_count(1)
