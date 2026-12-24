"""Seed the LOCAL OrangeHRM instance with test data through its REST API (v2).

Why the API and not SQL: the app owns id generation, password hashing, the
hs_hr_unique_id counters and cross-table consistency (employee <-> user <->
supervisor <-> leave). Going through the API keeps all of that valid.

Safety / behaviour
  * Refuses to run unless BASE_URL points at localhost/127.0.0.1/::1 -- it must
    never write into the public demo site.
  * Idempotent: every record is looked up first and only created if missing, so
    the script can be re-run (also after a partial failure).
  * Credentials come from .env (ORANGEHRM_USERNAME / ORANGEHRM_PASSWORD). Seeded
    user passwords come from SEED_USER_PASSWORD (default below is a local-only
    test value). Request bodies are never logged.

Usage (from the repo root, with the local stack running -- stack\\start.ps1):
    python scripts/seed_local_data.py
    python scripts/seed_local_data.py --dry-run      # connectivity + plan only
"""

from __future__ import annotations

import argparse
import html
import logging
import os
import re
import sys
from collections import Counter
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

from dotenv import load_dotenv
from playwright.sync_api import APIRequestContext, Playwright, sync_playwright

log = logging.getLogger("seed")

REPO_ROOT = Path(__file__).resolve().parent.parent
API = "/web/index.php/api/v2"
LOCAL_HOSTS = {"localhost", "127.0.0.1", "::1", "[::1]"}
# Local-only test credential for seeded accounts; override with SEED_USER_PASSWORD.
DEFAULT_SEED_PASSWORD = "Seed#Test2026x"

# OAuth2 client used by the Postman collections in postman/collections (Authorization Code + PKCE).
# Public client (no secret to commit). The server generates the clientId; it is logged on every run
# and must be set as `clientId` in the imported Postman environment (postman/environments/).
OAUTH_CLIENT_NAME = "OrangeHRM QA - Postman collections"
OAUTH_REDIRECT_URI = "https://oauth.pstmn.io/v1/callback"

# Stock OrangeHRM role ids (ohrm_user_role): 1 = Admin, 2 = ESS.
ROLE_ADMIN, ROLE_ESS = 1, 2

stats: Counter[str] = Counter()


class SeedError(RuntimeError):
    """Raised for any API failure; message never contains request payloads."""


# --------------------------------------------------------------------------- #
# Test data definitions
# --------------------------------------------------------------------------- #
JOB_TITLES = [
    "Software Engineer", "Senior Software Engineer", "Engineering Manager", "QA Engineer",
    "QA Lead", "DevOps Engineer", "HR Manager", "HR Specialist", "Payroll Specialist",
    "Sales Executive", "Sales Manager", "Finance Analyst",
]
EMPLOYMENT_STATUSES = ["Full-Time Permanent", "Full-Time Contract", "Part-Time", "Intern"]
JOB_CATEGORIES = ["Professionals", "Technicians", "Sales Workers", "Office and Administrative Support"]
PAY_GRADES = ["Grade 1", "Grade 2", "Grade 3"]
SKILLS = ["Python", "Test Automation", "SQL", "Payroll Processing", "Negotiation"]
TERMINATION_REASONS = ["Resigned", "Contract Not Renewed"]
LOCATIONS = [
    # name, ISO country code, city, province
    ("New York HQ", "US", "New York", "NY"),
    ("London Office", "GB", "London", ""),
    ("Toronto Office", "CA", "Toronto", "ON"),
    ("Long Beach Office", "US", "Long Beach", "CA"),
]
# (name, parent name or None for the organisation root)
SUBUNITS = [
    ("Engineering", None), ("Quality Assurance", "Engineering"), ("Human Resources", None),
    ("Sales", None), ("Finance", None),
]
LEAVE_TYPES = ["Annual Leave", "Sick Leave", "Casual Leave", "Unpaid Leave"]
LEAVE_ENTITLEMENTS = {"Annual Leave": 20, "Sick Leave": 10, "Casual Leave": 5}


@dataclass(frozen=True)
class Emp:
    emp_id: str
    first: str
    last: str
    title: str
    dept: str
    status: str
    category: str
    location: str
    joined: str
    gender: int  # 1 = male, 2 = female
    birthday: str
    nationality: str
    marital: str
    middle: str = ""
    supervisor: str | None = None  # emp_id of direct supervisor
    terminated: str | None = None  # termination date, if a past employee


EMPLOYEES = [
    Emp("SEED0001", "Priya", "Raman", "HR Manager", "Human Resources", "Full-Time Permanent", "Professionals", "New York HQ", "2019-03-04", 2, "1984-07-12", "Indian", "Married"),
    Emp("SEED0002", "Marcus", "Whitfield", "Engineering Manager", "Engineering", "Full-Time Permanent", "Professionals", "New York HQ", "2018-01-15", 1, "1980-02-23", "American", "Married", middle="James"),
    Emp("SEED0003", "Elena", "Kowalski", "QA Lead", "Quality Assurance", "Full-Time Permanent", "Professionals", "London Office", "2019-06-17", 2, "1987-11-02", "Polish", "Single", supervisor="SEED0002"),
    Emp("SEED0004", "Daniel", "Okafor", "Senior Software Engineer", "Engineering", "Full-Time Permanent", "Professionals", "New York HQ", "2020-02-10", 1, "1988-05-30", "Nigerian", "Married", supervisor="SEED0002"),
    Emp("SEED0005", "Aisha", "Rahman", "Software Engineer", "Engineering", "Full-Time Permanent", "Professionals", "Toronto Office", "2021-08-23", 2, "1993-09-14", "Canadian", "Single", supervisor="SEED0004"),
    Emp("SEED0006", "Liam", "Murphy", "Software Engineer", "Engineering", "Full-Time Contract", "Professionals", "London Office", "2022-04-04", 1, "1995-01-19", "Irish", "Single", supervisor="SEED0004"),
    Emp("SEED0007", "Sofia", "Garcia", "QA Engineer", "Quality Assurance", "Full-Time Permanent", "Technicians", "New York HQ", "2021-01-11", 2, "1992-03-08", "Spanish", "Married", middle="Maria", supervisor="SEED0003"),
    Emp("SEED0008", "Wei", "Zhang", "QA Engineer", "Quality Assurance", "Part-Time", "Technicians", "Toronto Office", "2022-09-12", 1, "1990-12-25", "Chinese", "Single", supervisor="SEED0003"),
    Emp("SEED0009", "Noah", "Becker", "DevOps Engineer", "Engineering", "Full-Time Permanent", "Technicians", "London Office", "2020-11-02", 1, "1991-06-17", "German", "Other", supervisor="SEED0002"),
    Emp("SEED0010", "Zoë", "O'Brien-Smith", "Software Engineer", "Engineering", "Intern", "Professionals", "New York HQ", "2026-06-01", 2, "2002-04-21", "British", "Single", supervisor="SEED0004"),
    Emp("SEED0011", "Carlos", "Núñez", "HR Specialist", "Human Resources", "Full-Time Permanent", "Office and Administrative Support", "New York HQ", "2021-05-24", 1, "1989-08-09", "Mexican", "Married", supervisor="SEED0001"),
    Emp("SEED0012", "Hannah", "Lindqvist", "Payroll Specialist", "Finance", "Full-Time Permanent", "Office and Administrative Support", "London Office", "2019-10-14", 2, "1986-10-03", "Swedish", "Married", supervisor="SEED0001"),
    Emp("SEED0013", "Tariq", "Hussain", "Finance Analyst", "Finance", "Full-Time Permanent", "Professionals", "London Office", "2020-07-20", 1, "1990-02-11", "Pakistani", "Single", supervisor="SEED0012"),
    Emp("SEED0014", "Grace", "Mwangi", "Sales Manager", "Sales", "Full-Time Permanent", "Sales Workers", "New York HQ", "2018-09-03", 2, "1982-12-01", "Kenyan", "Married"),
    Emp("SEED0015", "Ethan", "Brooks", "Sales Executive", "Sales", "Full-Time Permanent", "Sales Workers", "New York HQ", "2022-02-14", 1, "1994-07-27", "American", "Single", supervisor="SEED0014"),
    Emp("SEED0016", "Mia", "Tanaka", "Sales Executive", "Sales", "Part-Time", "Sales Workers", "Toronto Office", "2023-03-06", 2, "1996-05-05", "Japanese", "Single", supervisor="SEED0014"),
    Emp("SEED0017", "Oliver", "Dubois", "Sales Executive", "Sales", "Full-Time Contract", "Sales Workers", "London Office", "2023-10-02", 1, "1993-11-18", "French", "Married", supervisor="SEED0014"),
    Emp("SEED0018", "Fatima", "Al-Sayed", "Software Engineer", "Engineering", "Full-Time Permanent", "Professionals", "Toronto Office", "2022-06-20", 2, "1994-02-02", "Egyptian", "Single", supervisor="SEED0004"),
    Emp("SEED0019", "Lucas", "Almeida", "QA Engineer", "Quality Assurance", "Full-Time Contract", "Technicians", "New York HQ", "2023-01-09", 1, "1991-09-29", "Brazilian", "Single", supervisor="SEED0003"),
    # Past (terminated) employees -- exercise the "Current and Past" PIM filter.
    Emp("SEED0020", "Rachel", "Sutton", "Software Engineer", "Engineering", "Full-Time Permanent", "Professionals", "New York HQ", "2019-01-07", 2, "1989-03-15", "American", "Single", supervisor="SEED0002", terminated="2024-08-30"),
    Emp("SEED0021", "Victor", "Petrov", "Sales Executive", "Sales", "Full-Time Contract", "Sales Workers", "London Office", "2021-02-01", 1, "1987-01-26", "Russian", "Married", supervisor="SEED0014", terminated="2025-02-28"),
]
TERMINATION_REASON_FOR = {"SEED0020": "Resigned", "SEED0021": "Contract Not Renewed"}

# The built-in admin employee (created by the installer) has an empty job record. Fill only the
# blanks, so hand edits are never overwritten and the relative joined date does not move on re-runs.
ADMIN_EMP_ID = "0001"  # Ray Graves, the employee behind the .env login
ADMIN_PROFILE = {
    "title": "QA Engineer", "dept": "Quality Assurance", "status": "Full-Time Contract",
    "category": "Technicians", "location": "Long Beach Office",
    "joined_days_ago": 7,
    "supervisor": "SEED0002",  # Marcus Whitfield
}


@dataclass(frozen=True)
class UserDef:
    username: str
    emp_id: str
    role: int
    enabled: bool = True


USERS = [
    UserDef("seed.admin", "SEED0001", ROLE_ADMIN),
    UserDef("seed.ess1", "SEED0005", ROLE_ESS),
    UserDef("seed.ess2", "SEED0007", ROLE_ESS),
    UserDef("seed.ess3", "SEED0011", ROLE_ESS),
    UserDef("seed.ess4", "SEED0015", ROLE_ESS),
    UserDef("seed.disabled", "SEED0006", ROLE_ESS, enabled=False),
    # ESS accounts that ALSO hold a derived role. The app computes these from the
    # employee's relationships (see seed_roles), they are not assignable on a user.
    UserDef("seed.supervisor", "SEED0014", ROLE_ESS),      # Supervisor: has direct reports
    UserDef("seed.projectadmin", "SEED0004", ROLE_ESS),    # ProjectAdmin: admin of projects
    UserDef("seed.hiringmanager", "SEED0002", ROLE_ESS),   # HiringManager: owns vacancies
    UserDef("seed.interviewer", "SEED0009", ROLE_ESS),     # Interviewer: on an interview panel
    UserDef("seed.reviewer", "SEED0012", ROLE_ESS),        # Reviewer: reviews a direct report
]


# --- Data that makes the derived roles real -------------------------------- #
CUSTOMERS = ["Acme Corporation", "Globex Ltd"]
# (project, customer, project admin emp_ids)
PROJECTS = [
    ("Website Redesign", "Acme Corporation", ["SEED0004"]),
    ("Payments Platform", "Globex Ltd", ["SEED0004", "SEED0009"]),
]
# (vacancy, job title, hiring manager emp_id, positions)
VACANCIES = [
    ("QA Engineer - New York", "QA Engineer", "SEED0002", 2),
    ("Payroll Specialist - London", "Payroll Specialist", "SEED0001", 1),
]


@dataclass(frozen=True)
class CandidateDef:
    first: str
    last: str
    email: str
    vacancy: str
    stage: str  # applied | shortlisted | interview | rejected


CANDIDATES = [
    CandidateDef("Jordan", "Ellis", "jordan.ellis@example.test", "QA Engineer - New York", "applied"),
    CandidateDef("Priyanka", "Nair", "priyanka.nair@example.test", "QA Engineer - New York", "shortlisted"),
    CandidateDef("Samuel", "Adeyemi", "samuel.adeyemi@example.test", "QA Engineer - New York", "interview"),
    CandidateDef("Chloe", "Martin", "chloe.martin@example.test", "Payroll Specialist - London", "rejected"),
]
INTERVIEWERS = ["SEED0009", "SEED0003"]  # Noah Becker, Elena Kowalski
# Performance: KPI for a job title + one active review (reviewer = employee's supervisor).
KPI_JOB_TITLE = "Finance Analyst"
KPIS = ["Forecast accuracy", "Month-end close timeliness"]
REVIEW_EMPLOYEE = "SEED0013"  # Tariq Hussain
REVIEWER = "SEED0012"         # Hannah Lindqvist, Tariq's supervisor -> holds the Reviewer role
REVIEW_PERIOD = ("2026-01-01", "2026-06-30", "2026-07-31")  # start, end, due


@dataclass(frozen=True)
class LeaveReq:
    """Leave request applied as the employee's ESS user, then actioned by Admin."""

    username: str  # ESS applicant (must exist in USERS)
    leave_type: str
    start_offset_days: int  # relative to today, snapped forward to a weekday
    working_days: int
    action: str | None  # None = leave Pending; else APPROVE | REJECT
    comment: str


ACTION_LABEL = {"APPROVE": "approved", "REJECT": "rejected"}
LEAVE_REQUESTS = [
    LeaveReq("seed.ess1", "Annual Leave", -60, 2, "APPROVE", "Seed: past approved annual leave"),
    LeaveReq("seed.ess2", "Sick Leave", -20, 1, "APPROVE", "Seed: past approved sick day"),
    LeaveReq("seed.ess3", "Annual Leave", -10, 1, "REJECT", "Seed: rejected annual leave"),
    LeaveReq("seed.ess1", "Annual Leave", 7, 2, None, "Seed: pending annual leave"),
    LeaveReq("seed.ess4", "Casual Leave", 10, 1, None, "Seed: pending casual leave"),
    LeaveReq("seed.ess2", "Annual Leave", 14, 1, "APPROVE", "Seed: upcoming approved leave"),
]


# --------------------------------------------------------------------------- #
# API client
# --------------------------------------------------------------------------- #
class Client:
    def __init__(self, pw: Playwright, base_url: str) -> None:
        self.base_url = base_url
        self.ctx: APIRequestContext = pw.request.new_context(base_url=base_url)

    def login(self, username: str, password: str) -> None:
        resp = self.ctx.get("/web/index.php/auth/login")
        # PHP gives the token to its Vue form as :token="..."; OrangeHRM-Python builds the form with a hidden input.
        match = re.search(r':token="([^"]+)"|<input[^>]*name="_token"[^>]*value="([^"]+)"', resp.text())
        if not match:
            raise SeedError("Could not find the CSRF token on the login page.")
        token = html.unescape(match.group(1) or match.group(2)).strip('"')
        resp = self.ctx.post(
            "/web/index.php/auth/validate",
            form={"_token": token, "username": username, "password": password},
        )
        if "auth/login" in resp.url or "dashboard" not in resp.url:
            raise SeedError(f"Login failed for user '{username}' (check credentials).")

    def request(self, method: str, path: str, *, params: dict[str, Any] | None = None,
                body: dict[str, Any] | None = None) -> dict[str, Any]:
        resp = self.ctx.fetch(f"{API}/{path}", method=method, params=params, data=body)
        if not resp.ok:
            raise SeedError(f"{method} {path} -> HTTP {resp.status}: {resp.text()[:300]}")
        return resp.json()

    def get(self, path: str, **params: Any) -> dict[str, Any]:
        return self.request("GET", path, params=params or None)

    def post(self, path: str, body: dict[str, Any]) -> dict[str, Any]:
        return self.request("POST", path, body=body)

    def put(self, path: str, body: dict[str, Any]) -> dict[str, Any]:
        return self.request("PUT", path, body=body)

    def dispose(self) -> None:
        self.ctx.dispose()


def find_by_name(items: list[dict[str, Any]], name: str, key: str = "name") -> dict[str, Any] | None:
    return next((i for i in items if str(i.get(key, "")).strip().lower() == name.lower()), None)


def ensure_named(c: Client, label: str, path: str, name: str, key: str = "name",
                 extra: dict[str, Any] | None = None) -> int:
    """Return the id of lookup record `name` under `path`, creating it if absent.

    `key` is the API field that holds the name (job titles use "title").
    """
    items = c.get(path, limit=500)["data"]
    found = find_by_name(items, name, key)
    if found:
        stats[f"{label}: existing"] += 1
        return int(found["id"])
    created = c.post(path, {key: name, **(extra or {})})["data"]
    stats[f"{label}: created"] += 1
    log.info("created %s '%s'", label, name)
    return int(created["id"])


# --------------------------------------------------------------------------- #
# Seeding steps
# --------------------------------------------------------------------------- #
def flatten_subunits(nodes: list[dict[str, Any]]) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for n in nodes:
        out.append(n)
        out.extend(flatten_subunits(n.get("children") or []))
    return out


def seed_lookups(c: Client) -> dict[str, dict[str, int]]:
    ids: dict[str, dict[str, int]] = {k: {} for k in
        ("title", "status", "category", "grade", "skill", "reason", "location", "dept", "nat", "reporting")}

    for n in JOB_TITLES:
        ids["title"][n] = ensure_named(c, "job title", "admin/job-titles", n, key="title")
    for n in EMPLOYMENT_STATUSES:
        ids["status"][n] = ensure_named(c, "employment status", "admin/employment-statuses", n)
    for n in JOB_CATEGORIES:
        ids["category"][n] = ensure_named(c, "job category", "admin/job-categories", n)
    for n in PAY_GRADES:
        ids["grade"][n] = ensure_named(c, "pay grade", "admin/pay-grades", n)
    for n in SKILLS:
        ids["skill"][n] = ensure_named(c, "skill", "admin/skills", n)
    for n in TERMINATION_REASONS:
        ids["reason"][n] = ensure_named(c, "termination reason", "pim/termination-reasons", n)

    existing_locs = c.get("admin/locations", limit=500)["data"]
    for name, country, city, province in LOCATIONS:
        found = find_by_name(existing_locs, name)
        if found:
            stats["location: existing"] += 1
            ids["location"][name] = int(found["id"])
            continue
        body = {"name": name, "countryCode": country, "city": city}
        if province:
            body["province"] = province
        ids["location"][name] = int(c.post("admin/locations", body)["data"]["id"])
        stats["location: created"] += 1
        log.info("created location '%s'", name)

    tree = c.get("admin/subunits")["data"]
    root = tree[0]
    ids["dept"][root["name"]] = int(root["id"])
    for name, parent in SUBUNITS:
        flat = flatten_subunits(c.get("admin/subunits")["data"])
        found = find_by_name(flat, name)
        if found:
            stats["subunit: existing"] += 1
            ids["dept"][name] = int(found["id"])
            continue
        parent_id = ids["dept"][parent] if parent else int(root["id"])
        ids["dept"][name] = int(c.post("admin/subunits", {"name": name, "parentId": parent_id, "unitId": "", "description": ""})["data"]["id"])
        stats["subunit: created"] += 1
        log.info("created subunit '%s'", name)

    for item in c.get("admin/nationalities", limit=500)["data"]:
        ids["nat"][item["name"]] = int(item["id"])
    for item in c.get("pim/reporting-methods")["data"]:
        ids["reporting"][item["name"]] = int(item["id"])
    return ids


def is_terminated(job_details: dict[str, Any]) -> bool:
    record = job_details.get("employeeTerminationRecord") or {}
    return bool(record.get("id"))


def find_employee(c: Client, emp_id: str) -> int | None:
    rows = c.get("pim/employees", nameOrId=emp_id, includeEmployees="currentAndPast", limit=50)["data"]
    hit = next((r for r in rows if r.get("employeeId") == emp_id), None)
    return int(hit["empNumber"]) if hit else None


def seed_employees(c: Client, ids: dict[str, dict[str, int]]) -> dict[str, int]:
    emp_numbers: dict[str, int] = {}
    # Pass 1: create/update employees and job details (supervisors need every empNumber).
    for e in EMPLOYEES:
        n = find_employee(c, e.emp_id)
        if n is None:
            n = int(c.post("pim/employees", {"firstName": e.first, "middleName": e.middle,
                                             "lastName": e.last, "employeeId": e.emp_id})["data"]["empNumber"])
            stats["employee: created"] += 1
            log.info("created employee %s %s %s", e.emp_id, e.first, e.last)
        else:
            stats["employee: existing"] += 1
        emp_numbers[e.emp_id] = n

        detail = c.get(f"pim/employees/{n}/job-details")["data"]
        if is_terminated(detail):
            continue  # already terminated; the app rejects further job edits
        c.put(f"pim/employees/{n}/personal-details", {
            "firstName": e.first, "middleName": e.middle, "lastName": e.last, "employeeId": e.emp_id,
            "gender": e.gender, "maritalStatus": e.marital, "birthday": e.birthday,
            "nationalityId": ids["nat"].get(e.nationality),
        })
        c.put(f"pim/employees/{n}/job-details", {
            "joinedDate": e.joined, "jobTitleId": ids["title"][e.title],
            "empStatusId": ids["status"][e.status], "jobCategoryId": ids["category"][e.category],
            "subunitId": ids["dept"][e.dept], "locationId": ids["location"][e.location],
        })

    # Pass 2: reporting lines, then terminations.
    direct = ids["reporting"].get("Direct") or next(iter(ids["reporting"].values()))
    for e in EMPLOYEES:
        n = emp_numbers[e.emp_id]
        if e.supervisor:
            sup = emp_numbers[e.supervisor]
            current = c.get(f"pim/employees/{n}/supervisors", limit=50)["data"]
            if any(int(r["supervisor"]["empNumber"]) == sup for r in current):
                stats["supervisor link: existing"] += 1
            else:
                c.post(f"pim/employees/{n}/supervisors", {"empNumber": sup, "reportingMethodId": direct})
                stats["supervisor link: created"] += 1
        if e.terminated and not is_terminated(c.get(f"pim/employees/{n}/job-details")["data"]):
            c.post(f"pim/employees/{n}/terminations", {
                "terminationReasonId": ids["reason"][TERMINATION_REASON_FOR[e.emp_id]],
                "date": e.terminated, "note": "Seed: past employee"})
            stats["termination: created"] += 1
            log.info("terminated employee %s", e.emp_id)
    return emp_numbers


def seed_admin_profile(c: Client, ids: dict[str, dict[str, int]], emp_numbers: dict[str, int]) -> None:
    """Give the installer-created admin employee a job record and a supervisor (blanks only)."""
    n = find_employee(c, ADMIN_EMP_ID)
    if n is None:
        log.warning("admin employee '%s' not found; skipping admin profile", ADMIN_EMP_ID)
        return
    p = ADMIN_PROFILE
    cur = c.get(f"pim/employees/{n}/job-details")["data"]
    current = lambda key: (cur.get(key) or {}).get("id")  # noqa: E731
    body = {
        "joinedDate": cur.get("joinedDate") or (date.today() - timedelta(days=p["joined_days_ago"])).isoformat(),
        "jobTitleId": current("jobTitle") or ids["title"][p["title"]],
        "empStatusId": current("empStatus") or ids["status"][p["status"]],
        "jobCategoryId": current("jobCategory") or ids["category"][p["category"]],
        "subunitId": current("subunit") or ids["dept"][p["dept"]],
        "locationId": current("location") or ids["location"][p["location"]],
    }
    if (body["joinedDate"] == cur.get("joinedDate") and body["jobTitleId"] == current("jobTitle")
            and body["empStatusId"] == current("empStatus") and body["jobCategoryId"] == current("jobCategory")
            and body["subunitId"] == current("subunit") and body["locationId"] == current("location")):
        stats["admin job details: existing"] += 1
    else:
        c.put(f"pim/employees/{n}/job-details", body)
        stats["admin job details: filled"] += 1
        log.info("filled job details for admin employee %s", ADMIN_EMP_ID)

    sup = emp_numbers[p["supervisor"]]
    if c.get(f"pim/employees/{n}/supervisors", limit=50)["data"]:
        stats["admin supervisor link: existing"] += 1  # any supervisor counts; do not add a second
    else:
        direct = ids["reporting"].get("Direct") or next(iter(ids["reporting"].values()))
        c.post(f"pim/employees/{n}/supervisors", {"empNumber": sup, "reportingMethodId": direct})
        stats["admin supervisor link: created"] += 1
        log.info("set supervisor of admin employee %s to %s", ADMIN_EMP_ID, p["supervisor"])


def seed_oauth_client(c: Client) -> str:
    """Ensure the Postman OAuth2 client exists (public, PKCE); return its non-secret clientId.

    `confidential` must be sent explicitly: the API treats an omitted value as confidential, which would
    make the token endpoint demand a client secret that the Postman collections do not have."""
    payload = {"name": OAUTH_CLIENT_NAME, "redirectUri": OAUTH_REDIRECT_URI, "enabled": True, "confidential": False}
    found = find_by_name(c.get("admin/oauth-clients", limit=100)["data"], OAUTH_CLIENT_NAME)
    if found is None:
        created = c.post("admin/oauth-clients", payload)["data"]
        stats["oauth client: created"] += 1
        client_id = str(created["clientId"])
    else:
        client_id = str(found["clientId"])
        if found.get("confidential") or not found.get("enabled") or found.get("redirectUri") != OAUTH_REDIRECT_URI:
            c.put(f"admin/oauth-clients/{found['id']}", payload)
            stats["oauth client: updated"] += 1
        else:
            stats["oauth client: existing"] += 1
    log.info("OAuth clientId for Postman: %s  (redirect URI %s)", client_id, OAUTH_REDIRECT_URI)
    return client_id


def seed_users(c: Client, emp_numbers: dict[str, int], password: str) -> None:
    existing = c.get("admin/users", limit=500)["data"]
    for u in USERS:
        if find_by_name(existing, u.username, key="userName"):
            stats["user: existing"] += 1
            continue
        c.post("admin/users", {"username": u.username, "password": password, "status": u.enabled,
                               "userRoleId": u.role, "empNumber": emp_numbers[u.emp_id]})
        stats["user: created"] += 1
        log.info("created user '%s'", u.username)


def seed_leave(c: Client, emp_numbers: dict[str, int], base_url: str, pw: Playwright, password: str) -> None:
    today = date.today()
    # The leave period must be defined before any leave data can be created.
    if not c.get("leave/leave-period")["meta"].get("leavePeriodDefined"):
        c.put("leave/leave-period", {"startMonth": 1, "startDay": 1})
        stats["leave period: defined (Jan 1)"] += 1

    type_ids = {n: ensure_named(c, "leave type", "leave/leave-types", n, extra={"situational": False}) for n in LEAVE_TYPES}

    # Entitlements for the current and next calendar year (leave period = Jan 1 - Dec 31).
    # POSTing onto an existing identical period would ADD to it, so check first.
    active = [e for e in EMPLOYEES if not e.terminated]
    for year in (today.year, today.year + 1):
        start, end = f"{year}-01-01", f"{year}-12-31"
        for e in active:
            n = emp_numbers[e.emp_id]
            for lt, days in LEAVE_ENTITLEMENTS.items():
                # Endpoint returns one object whose entitlement.current is the period total (not a list).
                summary = c.get(f"leave/employees/{n}/leave-entitlements", leaveTypeId=type_ids[lt],
                                fromDate=start, toDate=end)["data"]
                if float(summary.get("entitlement", {}).get("current") or 0) > 0:
                    stats["entitlement: existing"] += 1
                    continue
                c.post("leave/leave-entitlements", {"empNumber": n, "leaveTypeId": type_ids[lt],
                                                    "fromDate": start, "toDate": end, "entitlement": days})
                stats["entitlement: created"] += 1

    # Leave requests: applied as each ESS user (-> Pending), then actioned as Admin.
    users = {u.username: u for u in USERS}
    sessions: dict[str, Client] = {}
    try:
        for r in LEAVE_REQUESTS:
            u = users[r.username]
            n = emp_numbers[u.emp_id]
            start = snap_to_weekday(today + timedelta(days=r.start_offset_days))
            end = add_working_days(start, r.working_days - 1)
            statuses = "&".join(f"statuses[]={x}" for x in (-1, 0, 1, 2, 3))  # rejected..taken
            already = c.get(f"leave/employees/leave-requests?{statuses}", empNumber=n, fromDate=str(start),
                            toDate=str(end), includeEmployees="currentAndPast", limit=50)["data"]
            if any(x.get("leaveType", {}).get("name") == r.leave_type for x in already):
                stats["leave request: existing"] += 1
                continue
            if r.username not in sessions:
                sessions[r.username] = Client(pw, base_url)
                sessions[r.username].login(r.username, password)
            duration = {"type": "full_day"}
            created = sessions[r.username].post("leave/leave-requests", {
                "leaveTypeId": type_ids[r.leave_type], "fromDate": str(start), "toDate": str(end),
                "comment": r.comment, "duration": duration})["data"]
            stats["leave request: created"] += 1
            if r.action:
                c.put(f"leave/employees/leave-requests/{created['id']}", {"action": r.action})
                stats[f"leave request: {ACTION_LABEL[r.action]}"] += 1
            log.info("leave request %s %s..%s (%s)", r.leave_type, start, end, r.action or "PENDING")
    finally:
        for s in sessions.values():
            s.dispose()


def seed_time(c: Client, emp_numbers: dict[str, int]) -> None:
    """Customers + projects. Project admins make those employees hold the ProjectAdmin role."""
    try:
        c.get("time/customers", limit=1)
    except SeedError as exc:
        if "HTTP 403" not in str(exc):
            raise
        # Every Time API is blocked until the timesheet period exists (one-time system setting).
        c.put("time/time-sheet-period", {"startDay": 1})
        stats["timesheet period: defined (Monday)"] += 1

    customer_ids = {n: ensure_named(c, "customer", "time/customers", n, extra={"description": ""}) for n in CUSTOMERS}
    existing = c.get("time/projects", limit=500)["data"]
    for name, customer, admins in PROJECTS:
        if find_by_name(existing, name):
            stats["project: existing"] += 1
            continue
        c.post("time/projects", {"name": name, "customerId": customer_ids[customer],
                                 "projectAdminsEmpNumbers": [emp_numbers[a] for a in admins]})
        stats["project: created"] += 1
        log.info("created project '%s'", name)


def seed_recruitment(c: Client, ids: dict[str, dict[str, int]], emp_numbers: dict[str, int]) -> None:
    """Vacancies (-> HiringManager) and candidates moved through stages (interview -> Interviewer)."""
    existing = c.get("recruitment/vacancies", limit=100)["data"]
    vacancy_ids: dict[str, int] = {}
    for name, title, manager, positions in VACANCIES:
        found = find_by_name(existing, name)
        if found:
            stats["vacancy: existing"] += 1
            vacancy_ids[name] = int(found["id"])
            continue
        created = c.post("recruitment/vacancies", {
            "name": name, "jobTitleId": ids["title"][title], "employeeId": emp_numbers[manager],
            "numOfPositions": positions, "description": "Seed vacancy", "status": True, "isPublished": True})
        vacancy_ids[name] = int(created["data"]["id"])
        stats["vacancy: created"] += 1
        log.info("created vacancy '%s'", name)

    candidates = c.get("recruitment/candidates", limit=100)["data"]
    for d in CANDIDATES:
        found = next((x for x in candidates if x.get("firstName") == d.first and x.get("lastName") == d.last), None)
        if found:
            cand_id = int(found["id"])
            stats["candidate: existing"] += 1
        else:
            cand_id = int(c.post("recruitment/candidates", {
                "firstName": d.first, "lastName": d.last, "email": d.email, "vacancyId": vacancy_ids[d.vacancy],
                "consentToKeepData": True, "dateOfApplication": date.today().isoformat(),
                "comment": "Seed candidate"})["data"]["id"])
            stats["candidate: created"] += 1
            log.info("created candidate %s %s", d.first, d.last)

        # Advance only candidates still at the first stage, so re-runs do not re-transition them.
        status = c.get(f"recruitment/candidates/{cand_id}")["data"]
        label = (status.get("status") or {}).get("label") or (status.get("status") or {}).get("name") or ""
        if label != "Application Initiated" or d.stage == "applied":
            continue
        if d.stage == "rejected":
            c.put(f"recruitment/candidates/{cand_id}/reject", {"note": "Seed: rejected"})
            stats["candidate: rejected"] += 1
            continue
        c.put(f"recruitment/candidates/{cand_id}/shortlist", {"note": "Seed: shortlisted"})
        stats["candidate: shortlisted"] += 1
        if d.stage == "interview":
            c.post(f"recruitment/candidates/{cand_id}/shedule-interview", {
                "interviewName": "First interview",
                "interviewDate": (date.today() + timedelta(days=5)).isoformat(), "interviewTime": "10:00",
                "interviewerEmpNumbers": [emp_numbers[i] for i in INTERVIEWERS], "note": "Seed interview"})
            stats["candidate: interview scheduled"] += 1


def seed_performance(c: Client, ids: dict[str, dict[str, int]], emp_numbers: dict[str, int]) -> None:
    """KPIs + one active review. The reviewer must be the employee's supervisor."""
    title_id = ids["title"][KPI_JOB_TITLE]
    existing = c.get("performance/kpis", limit=100)["data"]
    for name in KPIS:
        if find_by_name(existing, name, key="title"):
            stats["kpi: existing"] += 1
            continue
        c.post("performance/kpis", {"title": name, "jobTitleId": title_id, "minRating": 1, "maxRating": 10,
                                    "isDefault": True})
        stats["kpi: created"] += 1
        log.info("created KPI '%s'", name)

    n = emp_numbers[REVIEW_EMPLOYEE]
    reviews = c.get("performance/manage/reviews", limit=100)["data"]
    if any(int((r.get("employee") or {}).get("empNumber", -1)) == n for r in reviews):
        stats["review: existing"] += 1
        return
    start, end, due = REVIEW_PERIOD
    c.post("performance/manage/reviews", {"empNumber": n, "reviewerEmpNumber": emp_numbers[REVIEWER],
                                          "startDate": start, "endDate": end, "dueDate": due,
                                          "activate": True})
    stats["review: created (activated)"] += 1
    log.info("created performance review for %s", REVIEW_EMPLOYEE)


def snap_to_weekday(d: date) -> date:
    while d.weekday() >= 5:
        d += timedelta(days=1)
    return d


def add_working_days(d: date, n: int) -> date:
    while n > 0:
        d = snap_to_weekday(d + timedelta(days=1))
        n -= 1
    return d


# --------------------------------------------------------------------------- #
# Entry point
# --------------------------------------------------------------------------- #
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dry-run", action="store_true", help="log in and report current counts; write nothing")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s", datefmt="%H:%M:%S")

    load_dotenv(REPO_ROOT / ".env")
    base_url = os.environ.get("BASE_URL", "").rstrip("/")
    host = urlparse(base_url).hostname or ""
    if host not in LOCAL_HOSTS:
        log.error("BASE_URL '%s' is not a local host. Refusing to seed a non-local OrangeHRM.", base_url)
        return 2
    username, admin_pw = os.environ.get("ORANGEHRM_USERNAME"), os.environ.get("ORANGEHRM_PASSWORD")
    if not username or not admin_pw:
        log.error("ORANGEHRM_USERNAME / ORANGEHRM_PASSWORD must be set in .env.")
        return 2
    seed_pw = os.environ.get("SEED_USER_PASSWORD", DEFAULT_SEED_PASSWORD)

    with sync_playwright() as pw:
        c = Client(pw, base_url)
        try:
            c.login(username, admin_pw)
            log.info("logged in to %s as '%s'", base_url, username)
            if args.dry_run:
                log.info("dry run: employees=%s users=%s (nothing written)",
                         c.get("pim/employees/count")["data"]["count"], c.get("admin/users", limit=1)["meta"]["total"])
                return 0
            ids = seed_lookups(c)
            emp_numbers = seed_employees(c, ids)
            seed_admin_profile(c, ids, emp_numbers)
            seed_users(c, emp_numbers, seed_pw)
            seed_oauth_client(c)
            seed_leave(c, emp_numbers, base_url, pw, seed_pw)
            seed_time(c, emp_numbers)
            seed_recruitment(c, ids, emp_numbers)
            seed_performance(c, ids, emp_numbers)
        except SeedError as exc:
            log.error("seeding aborted: %s", exc)
            log.info("Re-run after fixing the cause; completed steps are skipped.")
            return 1
        finally:
            c.dispose()

    log.info("done:")
    for k in sorted(stats):
        log.info("  %-34s %d", k, stats[k])
    return 0


if __name__ == "__main__":
    sys.exit(main())
