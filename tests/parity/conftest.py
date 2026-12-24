"""Fixtures for A/B parity tests: the same request goes to PHP OrangeHRM and to OrangeHRM-Python.

Both apps must be local and seeded (``scripts/seed_local_data.py``). Name them with ``PARITY_PHP_URL`` and
``PARITY_PY_URL`` (in ``.env`` or the shell). Without both, the tests skip, so a normal run is unaffected.
``python scripts/regression.py run port --php-url http://localhost:8080 -m parity`` starts a fresh port and
sets both for you.
"""

from __future__ import annotations

import os
from typing import Callable, Iterator

import pytest
from playwright.sync_api import APIRequestContext, Playwright

from utils.api_client import ApiLoginError, anonymous_session, is_local, open_session


@pytest.fixture(scope="session")
def apps() -> tuple[str, str]:
    php, port = os.getenv("PARITY_PHP_URL", ""), os.getenv("PARITY_PY_URL", "")
    if not php or not port:
        pytest.skip("A/B parity needs PARITY_PHP_URL and PARITY_PY_URL (PHP OrangeHRM and OrangeHRM-Python)")
    for url in (php, port):
        if not is_local(url):
            pytest.skip(f"parity tests send requests to both apps, so both must be local ({url} is not)")
    return php.rstrip("/"), port.rstrip("/")


@pytest.fixture(scope="session")
def both(apps: tuple[str, str], playwright: Playwright, seed_password: str) -> Iterator[Callable[[str], tuple[APIRequestContext, APIRequestContext]]]:
    """``both("seed.ess1")`` -> (PHP session, port session) for that seeded user; ``both("")`` is signed out."""
    opened: dict[str, tuple[APIRequestContext, APIRequestContext]] = {}

    def _open(username: str) -> tuple[APIRequestContext, APIRequestContext]:
        if username not in opened:
            try:
                opened[username] = tuple(
                    anonymous_session(playwright, url) if not username else open_session(playwright, url, username, seed_password)
                    for url in apps)
            except ApiLoginError as error:
                pytest.skip(f"{error}: run scripts/seed_local_data.py on both apps first")
        return opened[username]

    yield _open
    for pair in opened.values():
        for session in pair:
            session.dispose()
