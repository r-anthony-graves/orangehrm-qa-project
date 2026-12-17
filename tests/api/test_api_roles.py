"""Role-based access control (RBAC) over the REST API.

OrangeHRM has 7 roles. Admin and ESS are set on a user; Supervisor, ProjectAdmin, HiringManager,
Interviewer and Reviewer are derived from the employee's relationships. These tests log in as the
accounts created by ``scripts/seed_local_data.py`` (see docs/database/seed-data.md) and check both
sides of the boundary: what each role CAN reach and what it must be refused.

Local instance + seed data only (skipped with a clear reason otherwise).
"""

import pytest

from utils.api_client import API, ApiLoginError, get_json, open_session

ALL_NON_ADMIN = ["seed.ess1", "seed.supervisor", "seed.projectadmin", "seed.hiringmanager",
                 "seed.interviewer", "seed.reviewer"]

# (user, endpoint, expected HTTP status). Only cells that follow from the role's meaning are listed.
ACCESS_MATRIX = (
    [("seed.admin", "admin/users", 200), ("seed.admin", "performance/manage/reviews", 200)]
    # Admin-only: user management and review administration.
    + [(u, "admin/users", 403) for u in ALL_NON_ADMIN]
    + [(u, "performance/manage/reviews", 403) for u in ALL_NON_ADMIN]
    # Recruitment is for the hiring side only.
    + [("seed.hiringmanager", "recruitment/vacancies", 200), ("seed.interviewer", "recruitment/vacancies", 200)]
    + [(u, "recruitment/vacancies", 403) for u in ("seed.ess1", "seed.supervisor", "seed.projectadmin", "seed.reviewer")]
    + [("seed.hiringmanager", "recruitment/candidates", 200), ("seed.interviewer", "recruitment/candidates", 200)]
    + [(u, "recruitment/candidates", 403) for u in ("seed.ess1", "seed.supervisor", "seed.projectadmin", "seed.reviewer")]
    # Performance: reviewers and supervisors see the employee-review list; a plain employee does not.
    + [("seed.reviewer", "performance/employees/reviews", 200), ("seed.supervisor", "performance/employees/reviews", 200)]
    + [(u, "performance/employees/reviews", 403) for u in ("seed.ess1", "seed.interviewer")]
)

# Role group of each account, for `pytest -m <group>`; the other accounts are specialists.
ROLE_GROUPS = {"seed.admin": "admin_tasks", "seed.ess1": "employee", "seed.supervisor": "supervisor"}


def _names(body: dict) -> set[str]:
    return {item.get("name") or f'{item.get("firstName", "")} {item.get("lastName", "")}'.strip() for item in body["data"]}


@pytest.mark.parametrize(("user", "path", "expected"), [
    pytest.param(u, p, s, id=f"{u}-{p}-{s}", marks=getattr(pytest.mark, ROLE_GROUPS.get(u, "specialist")))
    for u, p, s in ACCESS_MATRIX])
def test_role_access_matrix(api_as, user, path, expected):
    """TC-API-016: each role gets exactly the access its definition implies (allowed -> 200, else 403)."""
    resp = api_as(user).get(f"{API}/{path}")

    assert resp.status == expected, f"{user} GET {path}: expected {expected}, got {resp.status}"


@pytest.mark.employee
def test_ess_user_cannot_see_other_employees(api_as):
    """TC-API-017: data scoping - a plain employee's employee list is empty, not the whole company."""
    assert get_json(api_as("seed.ess1"), "pim/employees", limit=100)["meta"]["total"] == 0


@pytest.mark.supervisor
def test_supervisor_sees_only_their_team(api_as):
    """TC-API-018: a supervisor's employee list is limited to their direct reports (Sales team)."""
    body = get_json(api_as("seed.supervisor"), "pim/employees", limit=100, includeEmployees="currentAndPast")

    assert _names(body) == {"Ethan Brooks", "Mia Tanaka", "Oliver Dubois", "Victor Petrov"}


@pytest.mark.specialist
def test_interviewer_sees_only_the_candidate_they_interview(api_as):
    """TC-API-019: an interviewer is scoped to the candidate(s) on their interview panel."""
    assert _names(get_json(api_as("seed.interviewer"), "recruitment/candidates", limit=100)) == {"Samuel Adeyemi"}


@pytest.mark.specialist
def test_hiring_manager_sees_their_vacancy(api_as):
    """TC-API-020: a hiring manager can see the vacancy they own."""
    assert "QA Engineer - New York" in _names(get_json(api_as("seed.hiringmanager"), "recruitment/vacancies", limit=100))


@pytest.mark.specialist
def test_project_admin_sees_the_projects_they_administer(api_as):
    """TC-API-021: a project admin can read the projects they administer."""
    assert _names(get_json(api_as("seed.projectadmin"), "time/projects", limit=100)) == {
        "Website Redesign", "Payments Platform"}


@pytest.mark.specialist
def test_reviewer_sees_the_review_assigned_to_them(api_as):
    """TC-API-022: the reviewer of an active review can see it in the employee-review list."""
    assert get_json(api_as("seed.reviewer"), "performance/employees/reviews", limit=100)["meta"]["total"] >= 1


def test_disabled_user_cannot_log_in(seed_loaded, playwright, base_url, seed_password):
    """TC-API-023: a disabled account is refused at login (and so never reaches the API)."""
    with pytest.raises(ApiLoginError):
        open_session(playwright, base_url, "seed.disabled", seed_password)
