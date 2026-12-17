"""What the four specialist roles can reach, checked with people who hold only that role.

The seeded accounts aren't used: two of them are also supervisors, which opens more screens.
"""

from __future__ import annotations

import pytest
from playwright.sync_api import expect

from pages.base_page import BasePage

pytestmark = [pytest.mark.regression, pytest.mark.specialist]

CLOSED_TO_ALL = ["admin/viewSystemUsers", "recruitment/viewJobVacancy", "performance/searchPerformanceReview",
                 "time/viewCustomers"]


@pytest.mark.parametrize("setup, person, own_screen, heading, recruitment, closed", [
    ("managed_project", "admin", "time/viewProjects", "Projects", False,
     ["pim/viewEmployeeList", "time/viewEmployeeTimesheet", "recruitment/viewCandidates"]),
    ("hiring_team", "manager", "recruitment/viewCandidates", "Candidates", True,
     ["pim/viewEmployeeList", "recruitment/addJobVacancy", "time/viewProjects"]),
    ("interview", "interviewer", "recruitment/viewCandidates", "Candidates", True,
     ["pim/viewEmployeeList", "recruitment/addCandidate", "time/viewProjects"]),
    # A reviewer has to be the employee's supervisor, so the employee list is open to them.
    ("active_review", "reviewer", "performance/searchEvaluatePerformanceReview", "Employee Reviews", False,
     ["performance/saveReview", "recruitment/viewCandidates", "time/viewProjects"]),
], ids=["project-admin", "hiring-manager", "interviewer", "reviewer"])
def test_specialist_reaches_only_their_own_screens(request, sign_in, setup, person, own_screen, heading, recruitment, closed):
    page = sign_in(getattr(request.getfixturevalue(setup), person))
    menu = page.locator(".oxd-main-menu-item")
    expect(menu.filter(has_text="My Info")).to_be_visible()
    expect(menu.filter(has_text="Recruitment")).to_have_count(int(recruitment))
    expect(menu.filter(has_text="Admin")).to_have_count(0)

    screen = BasePage(page).go(own_screen)
    expect(page.get_by_role("heading", name=heading).first).to_be_visible()
    for path in CLOSED_TO_ALL + closed:
        screen.go(path)
        expect(page.get_by_text("Credential Required"), f"{path} should be refused").to_be_visible()
