"""Add, edit, delete and validation for every record type that uses the standard list screens."""

from __future__ import annotations

import re
from typing import Iterator

import pytest
from playwright.sync_api import APIRequestContext, Page, expect

from pages.base_page import BasePage
from tests.site.records import RECORDS, Record
from utils.api_client import API, expect_status, get_json

every_record = pytest.mark.parametrize("record", RECORDS, ids=lambda r: r.id)


def _matching(api: APIRequestContext, record: Record, name: str) -> list[dict]:
    """Stored records whose name contains ``name``, read through the API rather than the screen."""
    return [r for r in get_json(api, record.api, **record.api_params)["data"] if name in str(r.get(record.api_key, ""))]


class Saves:
    """The page's writes to one record type's API that have not been answered yet.

    A click on Save can still be on its way when a test ends: under load the server answers seconds
    later. Cleaning up before then deletes the original, and a late duplicate save is then accepted
    and left behind. A live login provider left like that turns off OrangeHRM's password rules.
    """

    def __init__(self, page: Page, record: Record):
        self.page = page
        self.pending = 0
        writes = lambda request: request.method in ("POST", "PUT", "DELETE") and f"/api/v2/{record.api}" in request.url  # noqa: E731

        def sent(request) -> None:
            if writes(request):
                self.pending += 1

        def answered(request) -> None:
            if writes(request):
                self.pending -= 1

        page.on("request", sent)
        page.on("requestfinished", answered)
        page.on("requestfailed", answered)

    def settle(self, timeout_ms: int = 30_000) -> bool:
        """Wait until every write has been answered; False if some still hadn't been."""
        waited = 0
        while self.pending > 0 and waited < timeout_ms and not self.page.is_closed():
            self.page.wait_for_timeout(250)  # also lets Playwright deliver the events
            waited += 250
        return self.pending <= 0


@pytest.fixture
def saves(logged_in_page: Page, record: Record) -> Saves:
    return Saves(logged_in_page, record)


@pytest.fixture
def name(api_admin: APIRequestContext, record: Record, unique_suffix: str, saves: Saves) -> Iterator[str]:
    """A unique record name; anything still carrying it afterwards is deleted, once the page's saves are answered."""
    value = f"E2e {unique_suffix}"
    yield value
    saves.settle()
    leftovers = [r["id"] for r in _matching(api_admin, record, value)]
    if leftovers:
        expect_status(api_admin.fetch(f"{API}/{record.api}", method="DELETE", data={"ids": leftovers}), 200)


def _open(page: Page, url: str) -> BasePage:
    page.goto(f"/web/index.php/{url}", wait_until="networkidle")
    return BasePage(page)


def _add(page: Page, record: Record, name: str) -> BasePage:
    form = _open(page, record.add_url)
    form.fill_text(record.name_label, name)
    for fill in record.extra:
        fill(form)
    form.click_button("Save")
    return form


def _add_successfully(page: Page, record: Record, name: str) -> None:
    with page.expect_response(lambda r: r.request.method == "POST" and f"/api/v2/{record.api}" in r.url) as saved:
        form = _add(page, record, name)
    assert saved.value.status == 200, f"saving returned HTTP {saved.value.status}"
    if record.toast:
        form.verify_toast("Successfully Saved")
    else:
        page.wait_for_url(re.compile(rf"{record.add_url}/\d+$"))


def _show_row(page: Page, record: Record, name: str) -> BasePage:
    """Open the list and page forward until the row for ``name`` is on screen."""
    listing = _open(page, record.list_url)
    forward = page.locator(".oxd-pagination-page-item--previous-next:has(.bi-chevron-right)")
    expect(listing.rows().first).to_be_visible()
    while listing.rows(name).count() == 0 and forward.count():
        with page.expect_response(lambda r: f"/api/v2/{record.api}" in r.url):
            forward.click()
        page.wait_for_load_state("networkidle")
    expect(listing.rows(name)).to_have_count(1)
    return listing


@pytest.mark.e2e
@pytest.mark.regression
@every_record
def test_record_can_be_added_edited_and_deleted(logged_in_page, api_admin, record, name):
    page = logged_in_page
    _add_successfully(page, record, name)
    assert len(_matching(api_admin, record, name)) == 1, "the new record wasn't stored"

    _show_row(page, record, name).click_row_icon(name, "bi-pencil-fill")
    form = BasePage(page)
    box = form.field(record.name_label).locator("input")
    expect(box).to_have_value(name)  # the form fills from an API call; typing earlier is overwritten
    box.fill(f"{name} edited")
    with page.expect_response(lambda r: r.request.method == "PUT" and f"/api/v2/{record.api}" in r.url) as saved:
        form.click_button("Save")
    assert saved.value.status == 200, f"saving the edit returned HTTP {saved.value.status}"
    assert [r[record.api_key] for r in _matching(api_admin, record, name)] == [f"{name} edited"]

    listing = _show_row(page, record, f"{name} edited")
    listing.click_row_icon(name, "bi-trash")
    listing.confirm_delete()
    expect(listing.rows(name)).to_have_count(0)
    assert _matching(api_admin, record, name) == [], "the deleted record is still stored"


@pytest.mark.e2e
@pytest.mark.regression
@every_record
def test_deleting_a_record_can_be_cancelled(logged_in_page, api_admin, record, name):
    page = logged_in_page
    _add_successfully(page, record, name)

    listing = _show_row(page, record, name)
    listing.click_row_icon(name, "bi-trash")
    page.get_by_role("button", name="No, Cancel").click()

    expect(listing.rows(name)).to_have_count(1)
    assert len(_matching(api_admin, record, name)) == 1, "cancelling still deleted the record"


@pytest.mark.regression
@every_record
def test_record_required_fields(logged_in_page, record):
    form = _open(logged_in_page, record.add_url)

    form.click_button("Save")

    for label in (record.name_label, *record.other_required):
        expect(form.field_error(label)).to_have_text("Required")
    assert logged_in_page.url.endswith(record.add_url), "the empty form was accepted"


@pytest.mark.regression
@every_record
def test_record_name_has_a_length_limit(logged_in_page, api_admin, record, unique_suffix):
    form = _open(logged_in_page, record.add_url)

    form.fill_text(record.name_label, unique_suffix + "x" * 300)

    expect(form.field_error(record.name_label)).to_have_text(re.compile(r"Should not exceed \d+ characters"))


@pytest.mark.regression
@pytest.mark.parametrize("record", [r for r in RECORDS if r.unique], ids=lambda r: r.id)
def test_duplicate_record_is_rejected(logged_in_page, api_admin, record, name, saves):
    page = logged_in_page
    _add_successfully(page, record, name)

    form = _add(page, record, name)

    expect(form.field_error(record.unique_field or record.name_label)).to_have_text("Already exists")
    assert saves.settle(), "a save was still unanswered after 30 seconds"  # count after the server has answered
    assert len(_matching(api_admin, record, name)) == 1, "a duplicate was stored"
