"""Fixtures for the full-site tests.

Every test here needs a local OrangeHRM with the seed data, because most of them write data.
Tests create their own records and temporary employees, and remove them afterwards.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass
from datetime import date, timedelta
from typing import Any, Callable, Iterator

import pytest
from playwright.sync_api import APIRequestContext, Page, Playwright

from pages.login_page import LoginPage
from utils.api_client import API, expect_status, get_json, open_session

logger = logging.getLogger(__name__)

ESS_ROLE = 2
DIRECT_REPORTING = "Direct"
LEAVE_TYPE = "Annual Leave"


# One test switches the Buzz module off for a moment. With ``--dist loadgroup`` these never run side by side.
USES_BUZZ = ("module_can_be_switched", "buzz/", "test_post_", "dashboard_widgets")


@dataclass(frozen=True)
class Person:
    """A temporary employee, with a login when one was asked for."""

    number: int
    first: str
    last: str
    username: str = ""
    password: str = ""

    @property
    def name(self) -> str:
        return f"{self.first} {self.last}"


@pytest.fixture(autouse=True)
def _local_site_only(seed_loaded: None) -> None:
    """Skip the whole folder against any target that isn't a seeded local instance."""


def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    for item in items:
        if "tests/site/" in item.nodeid.replace("\\", "/"):
            item.add_marker(pytest.mark.site)
            if any(word in item.nodeid for word in USES_BUZZ):
                item.add_marker(pytest.mark.xdist_group("buzz"))
            elif "holiday]" in item.nodeid or "test_holidays_" in item.nodeid:
                # A precaution: a saved holiday was sometimes missing from OrangeHRM's list when these ran side
                # by side. The cause isn't proven. See "Open question" in docs/knowledge-base/shared-lists-and-settings.md.
                item.add_marker(pytest.mark.xdist_group("holiday"))


@pytest.fixture
def undo(api_admin: APIRequestContext) -> Iterator[list[Callable[[], Any]]]:
    """Steps to run after the test, newest first, even when the test fails."""
    steps: list[Callable[[], Any]] = []
    yield steps
    problems = []
    for step in reversed(steps):
        try:
            step()
        except Exception as error:  # keep going: one failed step must not leave the rest behind
            logger.exception("clean-up step failed")
            problems.append(str(error))
    assert not problems, f"clean-up failed, data may be left behind: {problems}"


@pytest.fixture
def create(api_admin: APIRequestContext, undo: list) -> Callable[..., dict[str, Any]]:
    """Create a record through the API and delete it afterwards: ``create("admin/skills", name="x")``."""

    def _create(path: str, **data: Any) -> dict[str, Any]:
        record = expect_status(api_admin.post(f"{API}/{path}", data=data), 200).json()["data"]
        undo.append(lambda: remove(api_admin, path, record["id"]))
        return record

    return _create


def remove(api: APIRequestContext, path: str, *ids: int) -> None:
    """Delete records by id. 404 means the test already deleted them."""
    response = api.fetch(f"{API}/{path}", method="DELETE", data={"ids": list(ids)})
    assert response.status in (200, 404), f"deleting {path} {ids} returned HTTP {response.status}"


@pytest.fixture
def hire(api_admin: APIRequestContext, undo: list, unique_suffix: str) -> Callable[..., Person]:
    """Create temporary employees. Deleting one also deletes their login, leave, claims and reviews."""
    count = 0

    def _hire(*, login: bool = False, supervisor: Person | None = None) -> Person:
        nonlocal count
        count += 1
        first, last = f"Temp{count}{unique_suffix}", f"Person{count}"
        number = expect_status(api_admin.post(f"{API}/pim/employees", data={
            "firstName": first, "lastName": last}), 200).json()["data"]["empNumber"]
        undo.append(lambda: remove(api_admin, "pim/employees", number))
        username = password = ""
        if login:
            username, password = f"temp{count}.{unique_suffix}", f"Temp-{unique_suffix}-Pw1!"
            expect_status(api_admin.post(f"{API}/admin/users", data={
                "username": username, "password": password, "status": True,
                "userRoleId": ESS_ROLE, "empNumber": number}), 200)
        if supervisor:
            methods = get_json(api_admin, "pim/reporting-methods", limit=0)["data"]
            direct = next(m["id"] for m in methods if m["name"] == DIRECT_REPORTING)
            expect_status(api_admin.post(f"{API}/pim/employees/{number}/supervisors", data={
                "empNumber": supervisor.number, "reportingMethodId": direct}), 200)
        return Person(number, first, last, username, password)

    return _hire


@pytest.fixture
def sign_in(new_context) -> Callable[..., Page]:
    """Sign in through the login form in a separate browser session."""

    def _sign_in(person: Person) -> Page:
        page = new_context().new_page()
        login = LoginPage(page)
        login.open()
        login.login(person.username, person.password)
        page.wait_for_url("**/dashboard/index")
        return page

    return _sign_in


@pytest.fixture
def worker(api_admin, undo, hire) -> Callable[..., Person]:
    """Hire someone whose logged hours are removed before they are.

    OrangeHRM keeps the hours of a deleted employee, and then refuses to delete the project.
    """
    def clear_hours(number: int) -> None:
        today = date.today()
        sheets = get_json(api_admin, f"time/employees/{number}/timesheets",
                          fromDate=(today - timedelta(days=7)).isoformat(),  # without dates the list is empty
                          toDate=(today + timedelta(days=7)).isoformat())["data"]
        for sheet in sheets:
            path = f"time/employees/timesheets/{sheet['id']}/entries"
            rows = [{"projectId": row["project"]["id"], "activityId": row["activity"]["id"]}
                    for row in get_json(api_admin, path)["data"]]
            expect_status(api_admin.put(f"{API}/{path}", data={"entries": [], "deletedEntries": rows}), 200)

    def _worker(supervisor: Person | None = None) -> Person:
        person = hire(login=True, supervisor=supervisor)
        undo.append(lambda: clear_hours(person.number))
        return person

    return _worker


@pytest.fixture
def entitle(api_admin) -> Callable[..., None]:
    """Give an employee annual leave for one year: this one, unless another is given."""
    def _entitle(person: Person, days: int = 5, year: int | None = None) -> None:
        types = get_json(api_admin, "leave/leave-types", limit=0)["data"]
        year = year or date.today().year
        expect_status(api_admin.post(f"{API}/leave/leave-entitlements", data={
            "empNumber": person.number, "leaveTypeId": next(t["id"] for t in types if t["name"] == LEAVE_TYPE),
            "fromDate": f"{year}-01-01", "toDate": f"{year}-12-31", "entitlement": days}), 200)
    return _entitle


@pytest.fixture
def claim_types(create, unique_suffix) -> tuple[str, str]:
    """A temporary (event, expense type)."""
    event = create("claim/events", name=f"Event {unique_suffix}", description="", status=True)
    expense = create("claim/expenses/types", name=f"Expense {unique_suffix}", description="", status=True)
    return event["name"], expense["name"]


@pytest.fixture
def api_for(playwright: Playwright, base_url: str, undo: list) -> Callable[[Person], APIRequestContext]:
    """An API session signed in as a temporary person, for preparing what they would have done earlier."""
    def _open(person: Person) -> APIRequestContext:
        session = open_session(playwright, base_url, person.username, person.password)
        undo.append(session.dispose)
        return session

    return _open


# --- specialist roles: each is held only through a project, a vacancy, an interview or a review ---
@dataclass(frozen=True)
class ManagedProject:
    """A project with its own admin, and another of the same customer that isn't theirs."""

    admin: Person
    id: int
    name: str
    customer: str
    other_id: int


@pytest.fixture
def managed_project(create, hire, unique_suffix) -> ManagedProject:
    admin = hire(login=True)
    customer = create("time/customers", name=f"Cust {unique_suffix}")
    project, other = (create("time/projects", name=f"{name} {unique_suffix}", customerId=customer["id"],
                             projectAdminsEmpNumbers=admins) for name, admins in (("Own", [admin.number]), ("Other", [])))
    return ManagedProject(admin, project["id"], project["name"], customer["name"], other["id"])


@dataclass(frozen=True)
class HiringTeam:
    """A hiring manager with two candidates, an interviewer, and a third candidate for someone else's vacancy."""

    manager: Person
    interviewer: Person
    vacancy: str
    candidate: dict[str, Any]
    second: dict[str, Any]
    outsider: dict[str, Any]


@pytest.fixture
def hiring_team(api_admin, create, hire, unique_suffix) -> HiringTeam:
    title = get_json(api_admin, "admin/job-titles", limit=1)["data"][0]

    def vacancy(name: str, manager: Person) -> dict[str, Any]:
        return create("recruitment/vacancies", name=f"{name} {unique_suffix}", jobTitleId=title["id"],
                      employeeId=manager.number, numOfPositions=1, description="temporary", status=True, isPublished=False)

    def candidate(name: str, job: dict[str, Any]) -> dict[str, Any]:
        return create("recruitment/candidates", firstName=f"{name}{unique_suffix}", middleName="", lastName="Idate",
                      email=f"{name}{unique_suffix}@example.com", contactNumber="", vacancyId=job["id"], keywords="",
                      comment="", dateOfApplication=date.today().isoformat(), consentToKeepData=False)

    manager, interviewer = hire(login=True), hire(login=True)
    own, other = vacancy("Own", manager), vacancy("Other", hire())
    return HiringTeam(manager, interviewer, own["name"], candidate("First", own), candidate("Second", own),
                      candidate("Outsider", other))


@pytest.fixture
def interview(api_admin, hiring_team) -> HiringTeam:
    """The hiring team after its first candidate has been shortlisted and given an interview."""
    path = f"{API}/recruitment/candidates/{hiring_team.candidate['id']}"
    expect_status(api_admin.put(f"{path}/shortlist", data={"note": None}), 200)
    expect_status(api_admin.post(f"{path}/shedule-interview", data={  # OrangeHRM's spelling
        "interviewName": "First interview", "interviewDate": date.today().isoformat(), "interviewTime": None,
        "interviewerEmpNumbers": [hiring_team.interviewer.number], "note": None}), 200)
    return hiring_team


@dataclass(frozen=True)
class ActiveReview:
    """An active review, and another one that belongs to a different reviewer."""

    reviewer: Person
    employee: Person
    id: int
    other_id: int


@pytest.fixture
def active_review(api_admin, create, hire, unique_suffix) -> ActiveReview:
    title = create("admin/job-titles", title=f"Job {unique_suffix}", description="", note="")
    create("performance/kpis", title=f"KPI {unique_suffix}", jobTitleId=title["id"], minRating=1, maxRating=10,
           isDefault=False)
    today = date.today()

    def start() -> tuple[Person, Person, int]:
        reviewer = hire(login=True)
        employee = hire(supervisor=reviewer)
        expect_status(api_admin.put(f"{API}/pim/employees/{employee.number}/job-details",
                                    data={"jobTitleId": title["id"]}), 200)
        review = expect_status(api_admin.post(f"{API}/performance/manage/reviews", data={
            "empNumber": employee.number, "reviewerEmpNumber": reviewer.number, "activate": True,
            "startDate": (today - timedelta(days=90)).isoformat(), "endDate": today.isoformat(),
            "dueDate": (today + timedelta(days=7)).isoformat()}), 200).json()["data"]
        return reviewer, employee, review["id"]

    reviewer, employee, number = start()
    return ActiveReview(reviewer, employee, number, start()[2])
