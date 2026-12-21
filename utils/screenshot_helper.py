import logging
from pathlib import Path
from datetime import datetime

from utils.settle import settle


logger = logging.getLogger(__name__)

SETTLE_TIMEOUT_MS = 5_000

# pytest-html report integration. The ``capture_evidence`` fixture in conftest
# points this at the running test's screenshot list so every screenshot we save
# can be embedded in the HTML report. ``None`` when no test is active.
_screenshot_sink: list | None = None


def register_screenshot(path: str) -> None:
    """Record a saved screenshot so the HTML report hook can embed it."""
    if _screenshot_sink is not None:
        _screenshot_sink.append(path)


def _safe_file_name(name: str) -> str:
    return (
        name.lower()
        .replace(" ", "_")
        .replace("/", "_")
        .replace("\\", "_")
        .replace(":", "_")
    )


def _safe_folder_name(name: str) -> str:
    return _safe_file_name(name).upper()


def take_screenshot(page, name: str, directory: str = "artifacts/screenshots") -> str | None:
    """Take a full-page screenshot and return the screenshot path, or None if capture failed."""
    screenshot_dir = Path(directory)
    screenshot_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_name = _safe_file_name(name)
    screenshot_path = screenshot_dir / f"{safe_name}_{timestamp}.png"

    # Wait for the page to actually settle rather than a blind fixed delay,
    # so evidence doesn't capture a half-rendered state but isn't padded with
    # unnecessary wait time either. Bounded: the test has already checked what
    # the screenshot shows (see utils/settle.py).
    settle(page, timeout_ms=SETTLE_TIMEOUT_MS)
    try:
        page.screenshot(path=str(screenshot_path), full_page=True)
    except Exception:  # the page may already be closed/crashed
        logger.warning("could not capture screenshot: %s", screenshot_path)
        return None

    register_screenshot(str(screenshot_path))
    return str(screenshot_path)


def take_requirement_screenshot(page, requirement_id: str, test_case_id: str, name: str) -> str | None:
    """Capture portfolio evidence for a requirement-driven test case."""
    requirement_dir = Path("evidence/screenshots") / _safe_folder_name(requirement_id)
    screenshot_name = f"{test_case_id}_{name}"
    return take_screenshot(page, screenshot_name, directory=str(requirement_dir))
