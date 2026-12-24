"""Puts every test in one role group, so a run can be split into smaller parts: ``pytest -m employee``.

The role is the one whose work the test checks, even if another person signs in along the way. Tests that sign in
as someone other than the admin say so with a marker. The rest are grouped here by what they use. The groups never
overlap, so running all of them once runs every test once.
"""

from __future__ import annotations

import pytest

ADMIN_GROUPS = {"test_every_screen.py": "admin_screens", "test_records.py": "admin_lists"}
ADMIN_REST = "admin_tasks"
GROUPS = (*ADMIN_GROUPS.values(), ADMIN_REST, "employee", "supervisor", "specialist", "signed_out", "parity")
SIGNS_IN_OTHERS = {"sign_in", "api_as"}


@pytest.hookimpl(tryfirst=True)
def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    unclear = []
    for item in items:
        chosen = [group for group in GROUPS if item.get_closest_marker(group)]
        if not chosen and not SIGNS_IN_OTHERS.intersection(item.fixturenames):
            chosen = [_default_group(item)]
            item.add_marker(chosen[0])
        if len(chosen) != 1:
            unclear.append(f"{item.nodeid} has {chosen or 'none'}")
        elif chosen[0].startswith("admin_"):
            item.add_marker("admin")
    if unclear:
        raise pytest.UsageError(f"each test needs exactly one role marker of {', '.join(GROUPS)}:\n" + "\n".join(unclear))


def _default_group(item: pytest.Item) -> str:
    uses_admin = "logged_in_page" in item.fixturenames or (
        item.path.parent.name == "api" and "api_admin" in item.fixturenames)
    return ADMIN_GROUPS.get(item.path.name, ADMIN_REST) if uses_admin else "signed_out"
