"""Fixtures for API tests.

Three tiers, so the same suite is safe everywhere:
  * read-only tests (``api_admin`` / ``api_anon``): run against any OrangeHRM, incl. the public demo.
  * write tests (``local_only``): skipped unless BASE_URL is a local instance.
  * role tests (``api_as``): local only AND need the seed data (scripts/seed_local_data.py).
"""

from __future__ import annotations

import importlib.util
import logging
import os
import sys
import uuid
from pathlib import Path
from typing import Callable, Iterator

import pytest
from playwright.sync_api import APIRequestContext, Playwright

from utils.api_client import API, ApiLoginError, anonymous_session, is_local, open_session

logger = logging.getLogger(__name__)

SEED_SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "seed_local_data.py"


def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    """Tag everything under tests/api with the ``api`` marker (so `-m api` / `-m "not api"` work)."""
    for item in items:
        if "tests/api/" in item.nodeid.replace("\\", "/"):
            item.add_marker(pytest.mark.api)


@pytest.fixture(scope="session")
def api_admin(playwright: Playwright, base_url: str, mock_data: dict) -> Iterator[APIRequestContext]:
    """Authenticated admin API session (credentials from .env via ``mock_data``)."""
    creds = mock_data["users"]["valid_admin"]
    ctx = open_session(playwright, base_url, creds["username"], creds["password"])
    yield ctx
    ctx.dispose()


@pytest.fixture(scope="session")
def api_anon(playwright: Playwright, base_url: str) -> Iterator[APIRequestContext]:
    ctx = anonymous_session(playwright, base_url)
    yield ctx
    ctx.dispose()


@pytest.fixture(scope="session")
def local_only(base_url: str) -> None:
    """Skip unless the target is a local instance: guards every mutating test."""
    if not is_local(base_url):
        pytest.skip(f"mutating/role API tests run only against a local OrangeHRM (BASE_URL is {base_url})")


@pytest.fixture(scope="session")
def seed_password() -> str:
    """Password of the seeded accounts: SEED_USER_PASSWORD, else the seed script's local default."""
    configured = os.getenv("SEED_USER_PASSWORD")
    if configured:
        return configured
    spec = importlib.util.spec_from_file_location("seed_local_data", SEED_SCRIPT)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module  # @dataclass resolves its module via sys.modules while executing
    spec.loader.exec_module(module)  # safe: the script only acts under ``if __name__ == "__main__"``
    return module.DEFAULT_SEED_PASSWORD


@pytest.fixture(scope="session")
def seed_loaded(local_only: None, playwright: Playwright, base_url: str, seed_password: str) -> None:
    """Skip role tests, with a clear reason, when the seed data has not been loaded."""
    try:
        open_session(playwright, base_url, "seed.admin", seed_password).dispose()
    except ApiLoginError:
        pytest.skip("seed accounts not found: run `python scripts/seed_local_data.py` first")


@pytest.fixture
def api_as(seed_loaded: None, playwright: Playwright, base_url: str, seed_password: str
           ) -> Iterator[Callable[[str], APIRequestContext]]:
    """Factory: ``api_as("seed.ess1")`` -> authenticated API context for that seeded user."""
    opened: list[APIRequestContext] = []

    def _open(username: str) -> APIRequestContext:
        ctx = open_session(playwright, base_url, username, seed_password)
        opened.append(ctx)
        return ctx

    yield _open
    for ctx in opened:
        ctx.dispose()


@pytest.fixture
def unique_suffix() -> str:
    """Short unique token so parallel/repeated runs never collide on names or ids."""
    return uuid.uuid4().hex[:7]


@pytest.fixture
def cleanup(api_admin: APIRequestContext, local_only: None) -> Iterator[dict[str, list[int]]]:
    """Register ids created by a test; they are deleted afterwards even if the test fails."""
    created: dict[str, list[int]] = {"pim/employees": [], "admin/job-titles": []}
    yield created
    for path, ids in created.items():
        if not ids:
            continue
        resp = api_admin.fetch(f"{API}/{path}", method="DELETE", data={"ids": ids})
        if resp.status not in (200, 404):  # 404 = the test already deleted it
            logger.warning("cleanup of %s %s returned HTTP %s", path, ids, resp.status)
