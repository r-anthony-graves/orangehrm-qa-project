"""Stop a run from hanging when Playwright's driver process dies.

Playwright's sync API waits for an answer by switching to a "dispatcher"
greenlet in a loop. If the driver process (node) exits, that greenlet has
finished, so each switch returns at once and the loop never ends: the test uses a
full CPU core forever and the run never finishes (seen with Playwright 1.60.0).

* ``install`` makes that wait raise ``PlaywrightDriverDied`` instead.
* ``restart_if_dead`` discards the dead Playwright session before the next test or
  retry, so pytest starts a new driver and browser.

This touches Playwright and pytest internals. Re-check it when either is upgraded.
"""

import asyncio
import logging
from typing import Any

import pytest
from playwright._impl._greenlets import MainGreenlet
from playwright.sync_api import Playwright


logger = logging.getLogger(__name__)


class PlaywrightDriverDied(RuntimeError):
    """The process that controls the browser is gone; this session can't continue."""


def _switch(self: MainGreenlet, *args: Any, **kwargs: Any) -> Any:
    if self.dead:
        # The finished event loop must not look like a running one to the next driver.
        asyncio._set_running_loop(None)
        raise PlaywrightDriverDied("the Playwright driver process has exited (not an application failure)")
    return super(MainGreenlet, self).switch(*args, **kwargs)


def install() -> None:
    """Make waiting on a dead driver raise. Safe to call more than once."""
    MainGreenlet.switch = _switch


def _is_dead(playwright: Playwright) -> bool:
    # The broken connection is recorded slightly before the dispatcher finishes, so check both.
    transport = playwright._impl_obj._connection._transport
    return playwright._dispatcher_fiber.dead or transport.on_error_future.done()


def restart_if_dead(item: pytest.Item) -> None:
    """Discard a dead Playwright session, and every fixture built on it."""
    for fixture_def in item.session._fixturemanager._arg2fixturedefs.get("playwright", ()):
        cached = fixture_def.cached_result
        if cached is None or cached[2] is not None or not _is_dead(cached[0]):
            continue
        logger.warning("the Playwright driver process died; starting a new one for %s", item.nodeid)
        try:
            fixture_def.finish(item._request)
        except Exception as exc:  # closing browsers of a dead driver always fails
            logger.debug("ignored while discarding the dead Playwright session: %r", exc)
