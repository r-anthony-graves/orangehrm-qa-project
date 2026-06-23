from pathlib import Path
from datetime import datetime


SCREENSHOT_SETTLE_TIME_MS = 2000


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


def take_screenshot(page, name: str, directory: str = "artifacts/screenshots") -> str:
    """Take a full-page screenshot and return the screenshot path."""
    screenshot_dir = Path(directory)
    screenshot_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_name = _safe_file_name(name)

    screenshot_path = screenshot_dir / f"{safe_name}_{timestamp}.png"
    page.wait_for_timeout(SCREENSHOT_SETTLE_TIME_MS)
    page.screenshot(path=str(screenshot_path), full_page=True)

    return str(screenshot_path)


def take_requirement_screenshot(page, requirement_id: str, test_case_id: str, name: str) -> str:
    """Capture portfolio evidence for a requirement-driven test case."""
    requirement_dir = Path("evidence/screenshots") / _safe_folder_name(requirement_id)
    screenshot_name = f"{test_case_id}_{name}"
    return take_screenshot(page, screenshot_name, directory=str(requirement_dir))
