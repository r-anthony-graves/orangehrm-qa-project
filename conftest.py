import base64
import importlib.util
import logging
import os
import re
import sys
import urllib.error
import urllib.request
import uuid
from pathlib import Path
from datetime import datetime

import pytest
from dotenv import load_dotenv
from typing import Iterator

from playwright.sync_api import APIRequestContext, Playwright

from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from utils import playwright_guard, screenshot_helper
from utils.api_client import API, ApiLoginError, is_local, open_session


logger = logging.getLogger(__name__)

load_dotenv()
playwright_guard.install()

SEED_SCRIPT = Path(__file__).resolve().parent / "scripts" / "seed_local_data.py"
SCREENSHOT_DIR = Path("artifacts/screenshots")
SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)


@pytest.fixture(scope="session")
def base_url():
    """Override pytest-base-url's fixture so BASE_URL in .env drives navigation.

    Without this, relative ``page.goto`` calls would always use the URL hard-coded
    in pytest.ini and the BASE_URL env var would silently have no effect.
    """
    return os.getenv("BASE_URL", "https://opensource-demo.orangehrmlive.com")


@pytest.fixture(scope="session")
def target_app(base_url) -> str:
    """Which OrangeHRM is under test: "python" for OrangeHRM-Python, "php" for the original.

    ORANGEHRM_APP overrides it. Otherwise the server's own name decides: OrangeHRM-Python's server
    says "OrangeHRM-Python"; anything else, including a server that can't be reached, counts as PHP.
    """
    if os.getenv("ORANGEHRM_APP"):
        return os.environ["ORANGEHRM_APP"].lower()
    request = urllib.request.Request(base_url.rstrip("/") + "/web/index.php/auth/login", method="HEAD")
    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            server = response.headers.get("Server", "")
    except urllib.error.HTTPError as error:
        server = error.headers.get("Server", "")
    except OSError:
        server = ""
    return "python" if server.startswith("OrangeHRM-Python") else "php"


def _other_sites(base_url: str) -> re.Pattern:
    """Every web address that isn't on the OrangeHRM under test."""
    origin = re.escape(base_url.split("://", 1)[-1].split("/", 1)[0])
    return re.compile(rf"^(?!https?://{origin}(?:[/?#]|$))https?://")


@pytest.fixture
def new_context(new_context, base_url):
    """pytest-playwright's ``new_context``, but each context's pages reach only the OrangeHRM under test.

    Buzz posts can embed videos, and the dashboard shows recent posts: when a video site doesn't
    answer, the page never finishes loading and every sign-in times out. A test must not depend on
    other websites. Covers ``page``, ``logged_in_page`` and ``sign_in``, which all come through here.
    """
    blocked = _other_sites(base_url)

    def _new_context(**kwargs):
        context = new_context(**kwargs)
        context.route(blocked, lambda route: route.abort("blockedbyclient"))
        return context

    return _new_context


@pytest.fixture(scope="session")
def mock_data():
    """Central mock data used by the UI tests."""
    return {
        "users": {
            "valid_admin": {
                "username": os.getenv("ORANGEHRM_USERNAME", "Admin"),
                "password": os.getenv("ORANGEHRM_PASSWORD", "admin123"),
            },
            "invalid_login": {
                "username": "mock.invalid.user",
                "password": "mock-invalid-password",
            },
            "blank_login": {
                "username": "",
                "password": "",
            },
        },
        "password_validation": {
            "short_password": "abc",
            "mismatched_confirmation": "different",
        },
        "navigation_modules": ["Admin", "PIM", "Leave", "Time", "Recruitment", "My Info"],
    }


@pytest.fixture(scope="session")
def local_only(base_url: str) -> None:
    """Skip unless the target is a local instance: guards every mutating test."""
    if not is_local(base_url):
        pytest.skip(f"tests that write data or need seeded roles run only against a local OrangeHRM (BASE_URL is {base_url})")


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


@pytest.fixture(scope="session")
def api_admin(playwright: Playwright, base_url: str, mock_data: dict) -> Iterator[APIRequestContext]:
    """Authenticated admin API session (credentials from .env via ``mock_data``)."""
    creds = mock_data["users"]["valid_admin"]
    ctx = open_session(playwright, base_url, creds["username"], creds["password"])
    yield ctx
    ctx.dispose()


@pytest.fixture
def cleanup(api_admin: APIRequestContext, local_only: None) -> Iterator[dict[str, list[int]]]:
    """Register ids created by a test; they are deleted afterwards even if the test fails."""
    created: dict[str, list[int]] = {"pim/employees": [], "admin/job-titles": [], "admin/users": []}
    yield created
    for path, ids in created.items():
        if not ids:
            continue
        resp = api_admin.fetch(f"{API}/{path}", method="DELETE", data={"ids": ids})
        if resp.status not in (200, 404):  # 404 = the test already deleted it
            logger.warning("cleanup of %s %s returned HTTP %s", path, ids, resp.status)


@pytest.fixture
def unique_suffix() -> str:
    """Short unique token so parallel/repeated runs never collide on names or ids."""
    return uuid.uuid4().hex[:7]


def _login_via_ui(new_context, valid_admin):
    """Perform a real UI login in a throwaway context and return its storage_state.

    Goes through ``new_context`` (rather than ``browser.new_context`` directly) so
    this context is still wired into pytest-playwright's tracing/video/screenshot
    artifact recording like any other test context.
    """
    context = new_context()
    page = context.new_page()
    login_page = LoginPage(page)
    dashboard_page = DashboardPage(page)

    login_page.open()
    login_page.login(valid_admin["username"], valid_admin["password"])
    dashboard_page.verify_dashboard_loaded()

    state = context.storage_state()
    context.close()
    return state


@pytest.fixture(scope="session")
def _cached_login_state():
    """Mutable holder so ``logged_in_page`` can refresh the cached session in place."""
    return {"value": None}


@pytest.fixture
def logged_in_page(new_context, mock_data, _cached_login_state):
    """Return an authenticated page, reusing a cached login session across tests.

    Logging in through the UI for every test that merely needs an authenticated
    session is slow and redundant, so the session is established once per worker
    (via ``storage_state``) and reused. If an earlier test (e.g. a logout test)
    invalidated the shared session server-side, the redirect back to the login
    page is detected and a fresh login is performed transparently.
    """
    valid_admin = mock_data["users"]["valid_admin"]

    if _cached_login_state["value"] is None:
        _cached_login_state["value"] = _login_via_ui(new_context, valid_admin)

    context = new_context(storage_state=_cached_login_state["value"])
    page = context.new_page()
    page.goto("/web/index.php/dashboard/index")

    if "/auth/login" in page.url:
        context.close()
        _cached_login_state["value"] = _login_via_ui(new_context, valid_admin)
        context = new_context(storage_state=_cached_login_state["value"])
        page = context.new_page()
        page.goto("/web/index.php/dashboard/index")

    DashboardPage(page).verify_dashboard_loaded()
    logger.info("logged in as %s (storage_state reuse)", valid_admin["username"])

    yield page
    context.close()


@pytest.hookimpl(tryfirst=True)
def pytest_runtest_setup(item):
    """Start this test (or retry) with a new browser if the previous driver died."""
    playwright_guard.restart_if_dead(item)


def _capture_failure_screenshot(item):
    """Save a named full-page screenshot for a failed test and record it."""
    page = item.funcargs.get("page")
    if page is None:
        return
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    screenshot_path = SCREENSHOT_DIR / f"FAILED_{item.name}_{timestamp}.png"
    try:
        page.screenshot(path=str(screenshot_path), full_page=True)
    except Exception:  # the page may already be closed/crashed
        logger.warning("could not capture failure screenshot for %s", item.name)
        return
    item._evidence_screenshots.append(str(screenshot_path))
    logger.warning("test failed; saved failure screenshot -> %s", screenshot_path)


def _embed_screenshots(item, report):
    """Embed the test's captured screenshots into the HTML report as extras.

    Every ``take_requirement_screenshot`` call (and the failure screenshot) is
    recorded on the test node; here we base64-encode them and attach them as
    pytest-html extras so they render inline in the self-contained report.
    """
    pytest_html = item.config.pluginmanager.getplugin("html")
    if pytest_html is None:
        return

    extras = list(getattr(report, "extras", []))
    for path in getattr(item, "_evidence_screenshots", []):
        try:
            encoded = base64.b64encode(Path(path).read_bytes()).decode("ascii")
        except OSError:
            logger.warning("could not read screenshot for report: %s", path)
            continue
        # Prefix with the parent folder (the REQ-ID for evidence shots) so the
        # report identifies which requirement each screenshot belongs to.
        label = f"{Path(path).parent.name}/{Path(path).name}"
        extras.append(pytest_html.extras.png(encoded, name=label))
    report.extras = extras


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Store result status and embed captured screenshots into the HTML report."""
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)

    # Screenshots are only meaningful for the call phase. Attaching the extras
    # to the call report is what pytest-html renders against the test row.
    if report.when == "call":
        if report.failed:
            _capture_failure_screenshot(item)
        _embed_screenshots(item, report)


@pytest.fixture(autouse=True)
def capture_evidence(request):
    """Point the screenshot helper's sink at this test's screenshot list.

    Every requirement screenshot the test takes is recorded here so
    ``pytest_runtest_makereport`` can embed them into the HTML report.
    """
    request.node._evidence_screenshots = []
    screenshot_helper._screenshot_sink = request.node._evidence_screenshots
    try:
        yield
    finally:
        screenshot_helper._screenshot_sink = None
