"""Fixtures for API tests.

Three tiers, so the same suite is safe everywhere:
  * read-only tests (``api_admin`` / ``api_anon``): run against any OrangeHRM, incl. the public demo.
  * write tests (``local_only``): skipped unless BASE_URL is a local instance.
  * role tests (``api_as``): local only AND need the seed data (scripts/seed_local_data.py).

``local_only``, ``seed_password``, ``seed_loaded`` and ``unique_suffix`` live in the root conftest.py,
shared with the UI workflow tests.
"""

from __future__ import annotations

import logging
from typing import Callable, Iterator

import pytest
from playwright.sync_api import APIRequestContext, Playwright

from utils.api_client import API, anonymous_session, open_session

logger = logging.getLogger(__name__)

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
