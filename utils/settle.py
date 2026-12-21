"""Waiting for a page to finish loading its data, without hanging when Playwright loses track.

``wait_until="networkidle"`` waits until no request has been open for half a second. When a test
moves to another page while the last one still has requests open (right after signing in, the
dashboard does), Playwright sometimes never reports "networkidle" for the new page, even though
every request has long been answered, and the wait runs into its 30-second timeout. So pages are
opened with the default ``load`` and then given a bounded wait for network idle: unchanged when
the event comes, and a short delay instead of a failure when it doesn't.

Code that must wait for particular data should wait for it (``BasePage.go(..., data=...)``,
``BasePage.list_loads``, an ``expect``): under load, "networkidle" can also come before the app
has asked for its data.
"""

from __future__ import annotations

import logging

from playwright.sync_api import Page
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

logger = logging.getLogger(__name__)

SETTLE_TIMEOUT_MS = 10_000


def settle(page: Page, timeout_ms: int = SETTLE_TIMEOUT_MS) -> None:
    """Wait for network idle, for at most ``timeout_ms``; carry on if it isn't reported."""
    try:
        page.wait_for_load_state("networkidle", timeout=timeout_ms)
    except PlaywrightTimeoutError:
        logger.info("no network idle reported within %d ms on %s; carrying on", timeout_ms, page.url)
