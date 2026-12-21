# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A pytest + Playwright browser and API suite for OrangeHRM, paired with a manual-QA portfolio under `docs/`. **It is designed for a local OrangeHRM** (`BASE_URL` in a gitignored `.env` in the repo root; see `docs/test-execution/local-setup.md`). Without `.env` it falls back to the public demo (`https://opensource-demo.orangehrmlive.com`), where every test that writes data or needs seeded accounts is skipped (498 of 546 results) and the rest are subject to demo-site latency and occasional flakiness. There is no application source here. If many tests are skipped, check `.env` first; if they fail to connect, check that local OrangeHRM is running.

## Commands

Always run from the repository root (where `pytest.ini` lives); `addopts` and screenshot paths are relative to it.

```powershell
# First-time setup (creates .venv, installs deps + browser)
.\setup-pycharm-project.ps1
# or manually:
python -m pip install -r requirements.txt
python -m playwright install

python -m pytest -n 4 --dist loadgroup            # full suite, local OrangeHRM (chromium)
python -m pytest                                  # same, one test at a time
python -m pytest -m employee -n 4 --dist loadgroup  # one role group; see "Role groups" below
python -m pytest -m smoke                          # marker subset: smoke | regression | e2e | evidence
python -m pytest tests/test_login.py::test_valid_login   # single test
python -m pytest -n 3                              # parallel (pytest-xdist); see note below
python -m pytest -m api                            # API tests only (no browser); -m "not api" = UI only
```

Regression runs (fresh install or restored database, seed, run, compare with the baseline): `python scripts/regression.py run port|php|url` — see `docs/test-execution/regression-runs.md`. Its results go to `artifacts/history/`; `scripts/regression_plugin.py` records reruns, which JUnit hides. The PHP target is the original OrangeHRM 5.9.1 that OrangeHRM-Python replaces, built and checked with `python scripts/php_reference.py create|status|restore|snapshot` (see `docs/test-execution/php-reference.md`); run `status` first when PHP-only failures appear.

Local test data (local stack only, never the public demo): `python scripts/seed_local_data.py` — idempotent, API-based; see `docs/database/seed-data.md`.

Outputs land in `artifacts/reports/` (HTML report `orangehrm_report.html` + `junit.xml`). Browser/markers/report/tracing are all configured in `pytest.ini` `addopts` — no flags needed for a normal run.

**Use a fixed `-n` count, not `-n auto`, for parallel runs:** `-n 4 --dist loadgroup` locally, `-n 3` against the public demo. `-n auto` on a many-core machine launches that many browsers at once and reliably causes `Page.goto` timeouts on the demo. See `docs/test-execution/run-options.md` for the full run-options reference.

## Architecture

**Page Object Model.** `pages/base_page.py` holds the generic interactions every page needs — `click_button`, `verify_heading`, `verify_required_field_error`. `LoginPage`, `DashboardPage`, and `NavigationPage` extend `BasePage`; put shared UI helpers on `BasePage` rather than duplicating them in subclasses or tests. Tests instantiate page objects with the Playwright `page` fixture.

**Config / credentials flow.** `conftest.py` overrides pytest-base-url's `base_url` fixture so the `BASE_URL` env var (from `.env`, loaded via python-dotenv) actually drives navigation — without that override, relative `page.goto(...)` calls would silently use the `pytest.ini` value. Credentials and test data come from the session-scoped `mock_data` fixture, which reads `ORANGEHRM_USERNAME`/`ORANGEHRM_PASSWORD` (defaults `Admin`/`admin123`). Copy `.env.example` to `.env` to override.

**Authenticated tests** use the `logged_in_page` fixture, which logs in via the UI and returns the authenticated `page`. Prefer it over re-implementing login.

**API tests** (`tests/api/`, marker `api` applied automatically) use Playwright's `APIRequestContext` via `utils/api_client.py` — no extra dependency. Three safety tiers keep one suite safe against any target: read-only tests run everywhere (incl. the public demo); anything that creates or changes data uses the `local_only` fixture and skips unless `BASE_URL` is localhost; role tests (`api_as`) also need the accounts from `scripts/seed_local_data.py`. Writes must register ids in the `cleanup` fixture so they are deleted even when a test fails.

**Workflow tests** (`tests/test_leave_workflow.py`, marker `e2e`) drive a business task through the UI across two roles and use the API only to pick data and clean it up. They write data, so they use the same guards as the API role tests: `local_only`, `seed_password`, `seed_loaded` and `unique_suffix` live in the root `conftest.py`. Cancel or delete whatever a test creates in a fixture teardown.

**Full-site tests** (`tests/site/`, marker `site` applied automatically) cover every module through the browser, local + seeded only. Run them with `python -m pytest -m site -n 4 --dist loadgroup`; `loadgroup` keeps the test that switches Buzz off away from the other Buzz tests, and runs the holiday tests one at a time (see `tests/site/conftest.py`). Simple admin lists are data: add a `Record` to `records.py` or a `Screen` to `screens.py` instead of a new test. For people and records use the `hire`, `sign_in`, `create` and `undo` fixtures, which clean up in reverse order; logged hours outlive a deleted employee and block deleting the project, so timesheet tests use `worker`. For the specialist roles use `managed_project`, `hiring_team`, `interview` or `active_review`, which give a temporary person only that role; `seed.projectadmin` and `seed.hiringmanager` are also supervisors, so they see more. A test that changes a shared setting must restore it. Real OrangeHRM defects stay as strict `xfail` tests with a report in `docs/bug-reports/`. A defect that OrangeHRM-Python fixes uses `php_defect` (in `tests/site/test_human_error.py`) instead, so it is expected to fail on PHP only and must pass on the port; the `target_app` fixture in the root `conftest.py` tells the two apps apart by the server's name (override with `ORANGEHRM_APP=php|python`).

**Role groups.** `tests/conftest.py` puts every test in exactly one group: `signed_out`, `specialist`, `supervisor`, `employee`, `admin_lists`, `admin_screens` or `admin_tasks` (`admin` = the three admin groups). Run one with `python -m pytest -m employee -n 4 --dist loadgroup`. A test that uses `sign_in` or `api_as` needs an explicit marker (the role it is mainly about), or collection fails. A new group also needs a line in `pytest.ini`, `.run/` and `docs/test-execution/run-options.md`.

**Test runner page** (`runner/`, start with `python -m runner`) is a local web page that starts pytest and follows it through the plugin `runner/plugin.py`. Names come from the knowledge base; `runner/labels.py` words the variations. It can start programs, so keep it standard-library only, bound to 127.0.0.1, behind its Host and token checks, and never build a command from text the page sent. Its own tests are not part of the suite: `python -m pytest runner -o addopts=`. See `docs/test-execution/test-runner.md`.

**Waiting for pages.** Don't pass `wait_until="networkidle"` or call `wait_for_load_state("networkidle")`: after a navigation that cancels open requests (right after signing in, the dashboard has some), Playwright sometimes never reports network idle and the wait runs into its 30-second timeout. Navigate with the default `load`, then call `utils.settle.settle(page)`, a bounded wait (10 s) that carries on if the event never comes. Network idle can also come before the app has asked for its data, so before typing into a form that fills itself from stored data (or a screen that redraws when its data arrives, like Buzz) open it with `BasePage.go(path, data="<api path>")`, which waits for that reply and the loaders; after a click that reloads the page, wait for its `load` event. Browser contexts made through `new_context` (so `page`, `logged_in_page` and `sign_in` too) can reach only the OrangeHRM under test: the root `conftest.py` blocks other sites, because a Buzz post embedding a video once stalled every sign-in.

**Dead browser driver.** `utils/playwright_guard.py` makes Playwright raise instead of looping forever when its driver process dies, and the `pytest_runtest_setup` hook in the root `conftest.py` then restarts it before the next test (or before the retry, when `--reruns` is given). It patches Playwright and pytest internals, so re-check it (kill the driver during a test) when upgrading either. Why the driver dies is not known.

**Postman collection** (`postman/collections/OrangeHRM Open Source - REST API v2 docs.postman_collection.json`, Collection v2.1 JSON; keep Postman files as JSON, not YAML) is the REST API v2 reference, one request per operation, each with an expected-result test (shape only). Sign-in is OAuth2 Authorization Code + PKCE; `scripts/seed_local_data.py` creates the public client and logs the id for `{{clientId}}` in `postman/environments/OrangeHRM Local.postman_environment.json`, but the collection's auth settings must be given that id by hand. It contains writes and deletes, so local stack only. Exhaustive role coverage lives in `tests/api/`. A second collection, `OrangeHRM - User Stories.postman_collection.json` (Collection v2.1 JSON, imported into Postman together with `OrangeHRM Local.postman_environment.json`), has one folder per API-testable story (same `US-...` ids as the requirements document); folders sign in through the login form and need `seedPassword` set as a current value only, never saved to the file. A third, `OrangeHRM - API Suite.postman_collection.json`, is a short ordered run (46 requests, folders 01-07, run whole and in order); every check should pass. BUG-ORANGEHRM-001/002 are covered only in `tests/api/`. A fourth, `OrangeHRM - Demo Smoke.postman_collection.json` (19 requests, with `OrangeHRM Demo.postman_environment.json`), is the only one for the public demo and Postman cloud: keep it read-only (GET plus the sign-in form), and never put a private password in its environment. See `docs/test-execution/postman-collections.md`.

**Testing process page** (`process_page/`) builds `docs/index.html`, the public page for hiring managers, from the documents in `docs/`. Never edit `docs/index.html` by hand: change the document (or `process_page/page.html` for the layout), then run `python -m process_page` and commit both. Any change to the requirements, user stories, scenarios, test cases, matrix, test plan, bug reports, execution summary or knowledge base needs a rebuild, and so does moving a test, because the page links to line numbers; `python -m process_page --check` says whether one is due. The build stops if the documents disagree or use Markdown it can't show, so fix the document rather than the check. Every requirement needs a `**User story US-...:**` line. Keep it standard-library only. Its own tests are not part of the suite: `python -m pytest process_page -o addopts=`. See `docs/test-execution/testing-process-page.md`.

**Test knowledge base** (`docs/knowledge-base/`) is the portfolio-facing, plain-language explanation of every automated test. When you add, rename or remove a test, update its entry and run `python scripts/check_knowledge_base.py`, which fails on missing, stale or incomplete entries and broken links. It cannot check wording, so when a test's behaviour or results change, review that entry's "Limits" and "Latest result" too. Images there are committed and must come from a local instance or be cropped so they show no other people's data from the public demo.

**Two distinct screenshot mechanisms — keep them separate:**
- `conftest.py`'s `pytest_runtest_makereport` hook captures a `FAILED_*.png` into `artifacts/screenshots/` on any test failure (grabbing `page` from `item.funcargs` during the call phase).
- `utils/screenshot_helper.take_requirement_screenshot(page, "REQ-x.y", "TC-...", name)` captures **portfolio evidence** into `evidence/screenshots/<REQ-ID>/`, tied to a requirement and test case. Evidence tests carry `@pytest.mark.evidence`.

**Report embedding.** Both kinds of screenshot are embedded inline in the self-contained HTML report. The `capture_evidence` autouse fixture points `screenshot_helper._screenshot_sink` at the running test's screenshot list, so every `take_screenshot` call records its path; `pytest_runtest_makereport` then base64-encodes those paths and attaches them as pytest-html `extras.png` on the **call** report (teardown-phase extras are not rendered by pytest-html). If you add a new screenshot path, route it through `take_screenshot`/`register_screenshot` so it appears in the report automatically.

`artifacts/` = regenerable automation output (gitignored except `.gitkeep`); `evidence/` = requirement-traceable portfolio evidence. `docs/` holds the manual-QA artifacts (requirements, test cases, traceability matrix) that the `REQ-*`/`TC-*` IDs in tests map back to.

**Evidence tests follow a fixed shape.** Each `@pytest.mark.evidence` test in `tests/test_requirement_screenshots.py` logs in via `logged_in_page`, drives a `NavigationPage`/`BasePage` action, asserts the expected state, then calls `take_requirement_screenshot(page, "REQ-x.y", "TC-...", name)` — one call per requirement being evidenced. Comments in that file explain *why* a given assertion matters (e.g. "mismatched passwords must be rejected"); match that pattern for new evidence tests rather than just asserting visibility.

## Gotchas

- **No automatic retries:** `pytest.ini` doesn't retry failed tests, so a timing problem fails the run instead of hiding behind a pass. Fix the cause rather than adding retries back. For the public demo, whose transient timeouts usually pass on a second try, add `--reruns 2 --reruns-delay 2` (`pytest-rerunfailures` is still installed).
- This project is the git root. Do not reintroduce a nested project folder — running pytest from the wrong directory means `pytest.ini` isn't found, markers go unregistered (`PytestUnknownMarkWarning`), and artifacts land in the wrong place.
- There is no CI: the suite is run by hand. Don't add a GitHub Actions workflow.
