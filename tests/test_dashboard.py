import pytest

from pages.dashboard_page import DashboardPage
from utils.screenshot_helper import take_requirement_screenshot


@pytest.mark.smoke
@pytest.mark.evidence
def test_dashboard_loads_after_login(logged_in_page):
    dashboard_page = DashboardPage(logged_in_page)

    dashboard_page.verify_dashboard_loaded()
    take_requirement_screenshot(logged_in_page, "REQ-2.1", "TC-DASH-001", "dashboard_loaded")
