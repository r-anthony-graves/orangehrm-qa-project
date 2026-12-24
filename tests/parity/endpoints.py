"""The requests sent to both apps.

The read requests are the list-style GET operations of the REST API v2 reference collection
(``postman/collections``): one source for what the API offers. Operations that need an id are left out here
(the error tests cover unknown ids). Parameters the API requires are added from ``REQUIRED``.
"""

from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path

COLLECTION = Path(__file__).resolve().parents[2] / "postman" / "collections" / "OrangeHRM Open Source - REST API v2 docs.postman_collection.json"

REQUIRED = {
    "attendance/punch-in/overlaps": "date=2026-12-24&time=09:00&timezoneOffset=0",
    "dashboard/employees/leaves": "date=2026-12-24",
    "leave/employees/leave-entitlements": "leaveTypeId=1",
    "leave/holidays": "fromDate=2026-01-01&toDate=2026-12-31",
    "leave/overlap-leaves": "fromDate=2026-12-01&toDate=2026-12-02",
    "maintenance/candidates": "vacancyId=1",
}

# What each role may reach, and what is refused, are compared on both apps (statuses must agree).
ROLE_PATHS = (
    "admin/users", "admin/job-titles", "pim/employees", "pim/myself", "leave/leave-types", "leave/employees/leave-requests",
    "recruitment/vacancies", "recruitment/candidates", "performance/manage/reviews", "performance/employees/reviews",
    "time/employees/timesheets/list", "admin/subunits", "buzz/feed", "core/about", "claim/requests",
)
ROLES = ("seed.ess1", "seed.supervisor", "seed.hiringmanager", "seed.interviewer", "seed.projectadmin", "seed.reviewer")

# Requests that must be refused in the same way: ids that do not exist.
UNKNOWN = (
    "admin/job-titles/999999", "admin/users/999999", "pim/employees/999999", "leave/leave-types/999999",
    "recruitment/vacancies/999999", "admin/nationalities/999999", "admin/skills/999999",
)

# POST with an empty body must be refused with the same list of missing fields. Nothing is created.
EMPTY_CREATES = (
    "admin/job-titles", "admin/skills", "admin/educations", "admin/nationalities", "admin/employment-statuses",
    "admin/users", "pim/employees", "leave/leave-types", "recruitment/vacancies", "admin/memberships",
)


@lru_cache(maxsize=1)
def read_paths() -> tuple[str, ...]:
    paths: set[str] = set()

    def walk(items: list[dict]) -> None:
        for item in items:
            if "item" in item:
                walk(item["item"])
                continue
            request = item["request"]
            url = request["url"]["raw"] if isinstance(request["url"], dict) else request["url"]
            path = url.replace("{{baseUrl}}/api/v2/", "").split("?")[0]
            if request["method"] == "GET" and ":" not in path:
                paths.add(path)

    walk(json.loads(COLLECTION.read_text(encoding="utf-8"))["item"])
    return tuple(sorted(paths))


def with_required(path: str) -> str:
    return f"{path}?{REQUIRED[path]}" if path in REQUIRED else path
