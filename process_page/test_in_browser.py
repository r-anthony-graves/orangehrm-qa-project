"""Opens the built page in a browser. Needs Playwright's Chromium, but not OrangeHRM."""

from __future__ import annotations

import json
import re
from collections.abc import Iterator
from pathlib import Path

import pytest
from playwright.sync_api import Browser, Page, expect

from process_page.__main__ import render
from process_page.documents import ROOT

SECTIONS = {"overview": None, "stories": 71, "requirements": 71, "plan": None, "cases": 229, "traceability": None, "defects": 10}
GITHUB = "https://github.com/r-anthony-graves/orangehrm-qa-project/"


@pytest.fixture(scope="module")
def address(tmp_path_factory) -> str:
    file = tmp_path_factory.mktemp("page") / "index.html"
    file.write_text(render(ROOT), encoding="utf-8")
    return file.as_uri()


@pytest.fixture(scope="module")
def data(address) -> dict:
    html = render(ROOT)
    return json.loads(re.search(r'id="data">(.*?)</script>', html, re.S)[1])


@pytest.fixture
def site(page: Page, address: str) -> Iterator[Page]:
    """The page at its first view. Any script error fails the test."""
    errors: list[str] = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("console", lambda message: errors.append(message.text) if message.type == "error" else None)
    page.goto(address)
    yield page
    assert errors == []


def go(page: Page, place: str) -> None:
    page.evaluate("place => { location.hash = place }", place)


def test_opens_on_the_walk_through(site, data):
    expect(site).to_have_title("How I tested OrangeHRM")
    expect(site.get_by_role("heading", name="How I tested OrangeHRM", level=1)).to_be_visible()
    main = site.get_by_role("main")
    expect(main).to_contain_text("US-PIM-005")
    expect(main).to_contain_text(data["totals"]["date"])
    for number, label in (("71", "user stories"), ("229", "test cases"), ("212", "automated tests"), ("10", "defects found")):
        expect(main.locator(".figure").filter(has_text=label)).to_contain_text(number)


def test_walk_reaches_the_defect(site):
    step = site.locator(".step")
    for shown in ("US-PIM-005", "REQ-3.5", "Testing is based on risk", "TC-SITE-019", "Failed: known defect"):
        expect(step).to_contain_text(shown)
        expect(step).to_contain_text("Why this step matters")
        site.get_by_role("link", name=re.compile("^Next")).click()
    expect(step).to_contain_text("BUG-ORANGEHRM-003")
    expect(site.get_by_role("link", name=re.compile("^Next"))).to_have_count(0)
    site.get_by_role("link", name=re.compile("^Back")).click()
    expect(step).to_contain_text("Failed: known defect")


def test_walk_without_a_defect_ends_at_the_result(site):
    site.get_by_role("link", name="Screens Limited by Role").click()
    expect(site.locator(".steps a")).to_have_count(5)
    site.locator(".steps a").last.click()
    expect(site.locator(".step")).to_contain_text("No defect found. This is the usual outcome: 218 of 229 test cases passed.")


def test_every_section_opens(site, data):
    menu = site.get_by_role("navigation", name="Sections")
    for place, count in SECTIONS.items():
        menu.locator(f'a[href="#{place}"]').click()
        expect(menu.locator('a[aria-current="page"]')).to_have_attribute("href", f"#{place}")
        expect(site.get_by_role("main")).not_to_be_empty()
        if count:
            expect(site.locator(".list li")).to_have_count(count)


def test_every_item_opens(site, data):
    """Each item shows its own id and title, and its links lead to other items that exist."""
    items = [item for kind in ("stories", "requirements", "cases", "defects") for item in data[kind]]
    known = {item["id"] for item in items} | set(SECTIONS)
    walks = {f"walk/{story['id']}/1" for story in data["stories"]}
    seen = site.evaluate("""async ids => {
        const found = [];
        for (const id of ids) {
            location.hash = id;
            await new Promise(done => setTimeout(done));
            const item = document.querySelector('.item');
            found.push({id, text: item ? item.innerText : '', links: item ? [...item.querySelectorAll('a')].map(a => a.getAttribute('href')) : []});
        }
        return found;
    }""", [item["id"] for item in items])
    for item, view in zip(items, seen, strict=True):
        assert item["id"] in view["text"] and item["title"] in view["text"], item["id"]
        assert "undefined" not in view["text"] and "[object" not in view["text"] and "|---" not in view["text"], item["id"]
        bad = [a for a in view["links"] if not (a.startswith(GITHUB) or a[1:] in known | walks)]
        assert bad == [], item["id"]


def test_every_walk_opens(site, data):
    for story in data["stories"]:
        go(site, f"walk/{story['id']}/1")
        expect(site.locator(".step")).to_contain_text(story["id"])
        site.locator(".steps a").last.click()
        expect(site.locator(".step")).to_contain_text(re.compile("BUG-ORANGEHRM|No defect found|Not verified"))


def test_search(site):
    box = site.get_by_role("searchbox", name="Search")
    box.fill("EDUCATION")
    expect(site.locator(".found a").filter(has_text="TC-SITE-019")).to_be_visible()
    box.fill("bug-orangehrm-003")
    expect(site.locator(".found a")).to_have_count(1)
    box.fill("zzzz")
    expect(site.get_by_role("main")).to_contain_text("Nothing matches “zzzz”. Try an id such as TC-SITE-019 or a word such as leave.")
    box.fill("education")
    site.locator(".found a").filter(has_text="TC-SITE-019").click()
    expect(site.locator(".item")).to_contain_text("TC-SITE-019")
    expect(box).to_have_value("")


def test_traceability_filters(site, data):
    go(site, "traceability")
    rows = site.locator(".trace tbody tr")
    expect(rows).to_have_count(229)
    site.get_by_label("Epic").select_option(label="Performance Management")
    epic = next(e["id"] for e in data["epics"] if e["title"] == "Performance Management")
    expect(rows).to_have_count(sum(len(s["cases"]) for s in data["stories"] if s["epic"] == epic))
    site.get_by_label("Only with defects or unverified").check()
    expect(site.get_by_role("main")).to_contain_text("Every test case here passed.")
    site.get_by_label("Epic").select_option(label="All epics")
    expect(rows).to_have_count(11)


def test_unknown_address(site):
    go(site, "TC-OLD-001")
    expect(site.get_by_role("main")).to_contain_text("That item isn't here. It may have been renamed.")
    site.get_by_role("main").get_by_role("link", name="Overview").click()
    expect(site.locator(".step")).to_be_visible()


def test_back_button_leaves_a_search(site):
    go(site, "stories")
    go(site, "defects")
    site.get_by_role("searchbox").fill("leave")
    site.go_back()
    expect(site.locator(".list")).to_contain_text("US-LOGIN-001")
    expect(site.get_by_role("searchbox")).to_have_value("")


def test_skip_link_keeps_the_page_working(site, address):
    go(site, "stories")
    site.reload()
    site.keyboard.press("Tab")
    site.keyboard.press("Enter")
    expect(site.get_by_role("main")).to_be_focused()
    assert site.url.endswith("#stories")
    site.goto("about:blank")
    site.goto(address + "#main")
    expect(site.locator(".step")).to_be_visible()
    site.get_by_role("searchbox").fill("education")
    expect(site.locator(".found a").first).to_be_visible()


def test_back_button(site):
    go(site, "US-PIM-005")
    site.locator(".item").get_by_role("link", name=re.compile("TC-SITE-019")).click()
    expect(site.locator(".item h2")).to_have_text("Education records can be deleted")
    site.go_back()
    expect(site.locator(".item h2")).to_have_text("Employee Profile Records")


def test_list_keeps_its_place(site):
    """Opening an item far down a long list must not jump back to the top."""
    go(site, "cases")
    link = site.locator('.list a[href="#TC-SITE-100"]')
    link.click()
    expect(link).to_be_in_viewport()


@pytest.mark.parametrize("width", [390, 768, 1280])
def test_nothing_scrolls_sideways(site, width):
    site.set_viewport_size({"width": width, "height": 800})
    for place in (*SECTIONS, "US-PIM-005", "TC-API-024", "TC-LOGIN-001", "BUG-ORANGEHRM-002", "walk/US-API-003/4"):
        go(site, place)
        site.wait_for_timeout(20)
        assert site.evaluate("document.documentElement.scrollWidth - innerWidth") <= 0, place


def test_phone_shows_one_thing_at_a_time(site):
    site.set_viewport_size({"width": 390, "height": 800})
    go(site, "stories")
    expect(site.locator(".list")).to_be_visible()
    site.locator('.list a[href="#US-PIM-005"]').click()
    expect(site.locator(".item")).to_be_visible()
    expect(site.locator(".list")).to_be_hidden()
    site.go_back()
    expect(site.locator(".list")).to_be_visible()


def test_phone_list_keeps_its_place(site):
    site.set_viewport_size({"width": 390, "height": 800})
    go(site, "cases")
    link = site.locator('.list a[href="#TC-SITE-100"]')
    link.click()
    expect(site.locator(".item")).to_be_visible()
    assert site.evaluate("scrollY") == 0
    site.go_back()
    expect(link).to_be_in_viewport()
    site.locator('nav a[href="#stories"]').click()
    site.locator('nav a[href="#cases"]').click()
    expect(site.get_by_role("heading", name="Test cases", exact=True)).to_be_in_viewport()


def test_phone_menu_shows_the_current_section(site):
    site.set_viewport_size({"width": 390, "height": 800})
    go(site, "BUG-ORANGEHRM-001")
    expect(site.locator('nav a[aria-current="page"]')).to_be_in_viewport(ratio=1)


def test_a_shared_link_starts_the_keyboard_at_the_top(site, address):
    site.goto("about:blank")
    site.goto(address + "#TC-SITE-100")
    expect(site.locator('.list a[href="#TC-SITE-100"]')).to_be_in_viewport()
    site.keyboard.press("Tab")
    expect(site.get_by_role("link", name="Skip to the content")).to_be_focused()


def test_keyboard(site):
    site.keyboard.press("Tab")
    expect(site.get_by_role("link", name="Skip to the content")).to_be_focused()
    site.locator('nav a[href="#stories"]').focus()
    site.keyboard.press("Enter")
    site.locator('.list a[href="#US-PIM-005"]').focus()
    site.keyboard.press("Enter")
    expect(site.locator(".item h2")).to_be_focused()
    go(site, "overview")
    site.get_by_role("link", name=re.compile("^Next")).focus()
    site.keyboard.press("Enter")
    expect(site.locator(".step h2")).to_be_focused()


def test_without_javascript(browser: Browser, address: str):
    context = browser.new_context(java_script_enabled=False)
    try:
        page = context.new_page()
        page.goto(address)
        expect(page.get_by_text("This page needs JavaScript. You can read the same documents on GitHub:")).to_be_visible()
        links = page.get_by_role("main").get_by_role("link")
        expect(links).to_have_count(5)
        for link in links.all():
            assert (ROOT / link.get_attribute("href").removeprefix(GITHUB + "blob/master/")).exists()
    finally:
        context.close()
