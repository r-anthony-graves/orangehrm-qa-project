"""Fixtures for the full-site tests.

Every test here needs a local OrangeHRM with the seed data, because most of them write data.
Tests create their own records and temporary employees, and remove them afterwards.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass
from typing import Any, Callable, Iterator

import pytest
from playwright.sync_api import APIRequestContext, Page

from pages.login_page import LoginPage
from utils.api_client import API, expect_status, get_json

logger = logging.getLogger(__name__)

ESS_ROLE = 2
DIRECT_REPORTING = "Direct"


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
            elif "holiday]" in item.nodeid:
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
