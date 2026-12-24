# Test Run Options

Reference for the ways to invoke the suite. Always run from the repository root (where `pytest.ini` lives).

**The suite is designed for a local OrangeHRM.** Most tests create, change or delete data, so they're skipped anywhere else. The target comes from `BASE_URL` in a `.env` file in the repository root. Without that file, the tests use the public demo and most are skipped. See [Set up OrangeHRM locally](local-setup.md).

To choose tests by their plain-English names and watch them run in a browser, use the [test runner page](test-runner.md).

## Basic

```powershell
python -m pytest                # every test the target allows, chromium
python -m pytest -v              # verbose, one line per test
python -m pytest -v -s           # verbose + show print/log output live
```

## Run against the public demo

This is a quick look, not the full suite. It's what runs when there is no `.env` file. The tests sign in to `https://opensource-demo.orangehrmlive.com` with the demo's published account (`Admin` / `admin123`):

```powershell
python -m pytest -n 3
```

Expect **47 passed, 498 skipped and 1 xfailed** in Chromium. That was the result on December 17, 2026, in just over three minutes.

- The **498 skipped** results are from tests that create data or need prepared accounts. They never run against the shared demo.
- The **1 xfailed** test is a known OrangeHRM defect, [BUG-ORANGEHRM-001](../bug-reports/BUG-ORANGEHRM-001-nonexistent-employee-returns-422-instead-of-404.md).

Anyone can change the demo's data and settings, so a failure there isn't always a product defect. See [how to read the results](../knowledge-base/reading-results.md).

Postman cloud also uses the demo, through a separate read-only collection. See [Demo smoke, for Postman cloud](postman-collections.md#demo-smoke-for-postman-cloud).

## Run against a local OrangeHRM

This is the setup the suite is designed for, and it runs every test. Follow [Set up OrangeHRM locally](local-setup.md) once, start OrangeHRM, then run:

```powershell
python -m pytest -n 4 --dist loadgroup
```

Expect **532 passed and 14 xfailed** in Chromium. If OrangeHRM isn't running, the tests fail instead of being skipped.

To run a smaller part, [run by role](#run-by-role).

**If the browser driver dies:** Playwright controls the browsers through a separate driver process, which sometimes stops in the middle of a run. The cause isn't known. Playwright 1.60.0 then waits forever, so `utils/playwright_guard.py` starts a new driver for the next test. The test that was running fails, unless you added `--reruns`, in which case it is retried. You'll see `the Playwright driver process died` in the output. It isn't an OrangeHRM defect.

**If a test fails only sometimes:** failed tests aren't retried, so look at the reason in the HTML report and the trace. With `--reruns`, check retried tests too, even though they passed in the end. Tests run side by side, so a new test must not rely on company-wide totals or on suggested values such as the next employee ID.

## Run by role

Every test belongs to one group, named after the role whose work it checks. Run one group at a time to keep runs short:

```powershell
python -m pytest -m employee -n 4 --dist loadgroup
```

| Group | What it covers | Results | Time |
|---|---|---:|---:|
| `signed_out` | Sign-in, refused access and public pages | 18 | 8 s |
| `specialist` | Project admin, hiring manager, interviewer and reviewer | 39 | 1 min 1 s |
| `supervisor` | Approvals, reviews and what a supervisor can see | 16 | 42 s |
| `employee` | What an employee does, and what they must not reach | 50 | 1 min 8 s |
| `admin_lists` | Simple admin lists: add, edit, delete, validate | 114 | 2 min 10 s |
| `admin_screens` | Every screen opens for the administrator | 124 | 1 min 27 s |
| `admin_tasks` | Everything else the administrator does | 185 | 3 min 29 s |
| `parity` | A/B parity: the same request to PHP OrangeHRM and OrangeHRM-Python, answers compared; skipped unless `PARITY_PHP_URL` and `PARITY_PY_URL` name both apps ([how](../knowledge-base/ab-parity.md)) | 230 | 20 s |

Times are from December 16 and 17, 2026, on a local OrangeHRM with four workers. Of the 14 expected failures, 12 are in `admin_tasks` and 2 in `employee`.

- The groups don't overlap. Together they are the full suite.
- About 77% of the results belong to the administrator, so that role has three groups. `-m admin` runs all three.
- Combine groups with `or`: `-m "employee or supervisor"`.
- A test that signs in as several people belongs to the role it's mainly about. For example, a leave approval is in `supervisor`.

**In PyCharm,** choose a configuration from the run menu: `0 All tests`, or `1 Signed out` to `7 Admin tasks`, or `8 A-B parity`. They're stored in `.run/`.

**When you add a test** that signs in as someone other than the administrator, give it a role marker such as `@pytest.mark.employee`. Without one, pytest stops and names the test. Other tests are grouped automatically by `tests/conftest.py`.

## Run the full-site tests

`tests/site/` covers every OrangeHRM module. It needs a local OrangeHRM with the [seed data](../database/seed-data.md), and is skipped everywhere else.

```powershell
python -m pytest -m site -n 4 --dist loadgroup
```

This takes about six minutes. Keep `--dist loadgroup`: one test switches the Buzz module off for a moment, and this option stops the Buzz tests from running at the same time. It also runs the holiday tests one after another.

The tests create temporary employees and records and delete them afterwards. If a run is interrupted, some may be left behind. Temporary employees are named `Temp…`.

## Run a subset

```powershell
python -m pytest tests/test_login.py                       # one file
python -m pytest tests/test_login.py::test_valid_login      # one test
python -m pytest tests/test_login.py -k "invalid"           # name match
```

## Markers

Defined in `pytest.ini`:

| Marker | Covers |
|---|---|
| `smoke` | fast critical-path checks (login, dashboard, logout) |
| `regression` | broader requirement coverage |
| `e2e` | end-to-end flows that exercise functionality, not just navigation |
| `evidence` | requirement-driven screenshot capture for the QA portfolio |
| `api` | API-level tests in `tests/api/` (no browser; applied automatically) |
| `site` | full-site tests in `tests/site/` (local OrangeHRM only; applied automatically) |
| role groups | one per test, see [Run by role](#run-by-role) |

```powershell
python -m pytest -m smoke
python -m pytest -m "regression and not evidence"
python -m pytest -m "smoke or e2e"
python -m pytest -m api            # API tests only, no browser (~25 s locally)
python -m pytest -m "not api"      # UI tests only
```

API tests have three tiers, so the same command is safe against any target: read-only checks run everywhere (including the public demo); anything that creates or changes data is skipped unless `BASE_URL` is a local instance; role-based checks additionally need the accounts from `python scripts/seed_local_data.py` (skipped with a clear reason if absent). See `docs/database/seed-data.md`.

## Parallel execution

```powershell
python -m pytest -n 4 --dist loadgroup   # local OrangeHRM
python -m pytest -n 3                    # public demo
```

Use `-n 4 --dist loadgroup` on a local OrangeHRM, and `-n 3` on the public demo. Avoid
`-n auto`: on a many-core machine it launches that many browsers at once, which
reliably causes `Page.goto` timeouts on the shared demo site. A fixed small number gets most
of the speedup without overloading it.

## Browser

No `--browser` is set in `pytest.ini`, so pytest-playwright defaults to chromium. Override or add browsers with:

```powershell
python -m pytest --browser firefox
python -m pytest --browser webkit
python -m pytest --browser chromium --browser firefox   # both
python -m pytest --headed                                # watch it run
python -m pytest --headed --slowmo 500                   # slow down for debugging
```

## Failure diagnostics

Already enabled by default via `addopts` (`--tracing=retain-on-failure`, `--video=retain-on-failure`, `--screenshot=only-on-failure`). Failed tests aren't retried. To see more on a stubborn failure:

```powershell
python -m pytest --tracing on                # always capture trace, not just on failure
python -m pytest --reruns 2 --reruns-delay 2  # retry failures, e.g. against the slow public demo
python -m pytest -x                          # stop after first failure
python -m pytest --lf                        # re-run only last-failed tests
```

## Environment overrides

Copy `.env.example` to `.env` and edit, or set inline:

```powershell
$env:BASE_URL = "https://opensource-demo.orangehrmlive.com"
$env:ORANGEHRM_USERNAME = "Admin"
$env:ORANGEHRM_PASSWORD = "admin123"
python -m pytest
```

## Regression runs

To run from a known starting point (fresh install or restored database, then seed) and compare with
the last good run (new failures, fixed, flaky), use `scripts/regression.py`:

```powershell
python scripts/regression.py run port -m smoke
```

See [regression-runs.md](regression-runs.md).

## Outputs

| Path | Contents |
|---|---|
| `artifacts/reports/orangehrm_report.html` | Self-contained HTML report (open after a run) |
| `artifacts/reports/junit.xml` | JUnit XML for CI consumption |
| `artifacts/screenshots/` | `FAILED_*.png` captured on any test failure |
| `artifacts/test-results/` | Playwright traces/videos (`retain-on-failure`) |
| `artifacts/history/<target>/` | Regression runs: results, summaries and reports (`scripts/regression.py`) |
| `evidence/screenshots/<REQ-ID>/` | Portfolio evidence from `@pytest.mark.evidence` tests |
