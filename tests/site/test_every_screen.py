"""Every screen opens for an administrator, shows its own content and makes no failing request."""

from __future__ import annotations

import pytest
from playwright.sync_api import Page, Response, expect

from tests.site.screens import SCREENS, Screen
from utils.api_client import get_json
from utils.settle import settle


# Replies that are correct for the seed data, not faults: US tax details are switched off under
# PIM > Configuration, and the seeded job title has no specification file attached.
EXPECTED_REPLIES = {(403, "/tax-exemption"), (404, "/specification")}


@pytest.fixture(scope="session")
def any_employee(api_admin) -> int:
    return get_json(api_admin, "pim/employees", nameOrId="SEED0005")["data"][0]["empNumber"]


@pytest.mark.regression
@pytest.mark.parametrize("screen", SCREENS, ids=lambda s: s.path.replace("/empNumber/{emp}", ""))
def test_screen_opens(logged_in_page: Page, any_employee: int, screen: Screen) -> None:
    page = logged_in_page
    failed: list[str] = []

    def record(response: Response) -> None:
        expected = any(response.status == s and response.url.endswith(end) for s, end in EXPECTED_REPLIES)
        if response.status >= 400 and "/web/index.php/" in response.url and not expected:
            failed.append(f"HTTP {response.status} {response.request.method} {response.url}")

    page.on("response", record)
    path = screen.path.format(emp=any_employee)

    response = page.goto(f"/web/index.php/{path}")

    settle(page)

    assert response is not None and response.status == 200
    assert page.url.split("?")[0].endswith(path), f"redirected to {page.url}"
    if screen.heading:
        expect(page.get_by_role("heading", name=screen.heading).first).to_be_visible()
    if screen.landmark:
        expect(page.get_by_text(screen.landmark, exact=True).filter(visible=True).first).to_be_visible()
    assert not failed, "the screen opened, but some of its requests failed"
