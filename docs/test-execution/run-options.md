# Test Run Options

Reference for the ways to invoke the suite. Always run from the repository root (where `pytest.ini` lives).

## Basic

```powershell
python -m pytest                # full suite, chromium, ~3-4 min
python -m pytest -v              # verbose, one line per test
python -m pytest -v -s           # verbose + show print/log output live
```

## Run against the public demo

This is the default, so it needs no configuration. The tests sign in to `https://opensource-demo.orangehrmlive.com` with the demo's published account (`Admin` / `admin123`):

```powershell
python -m pytest -n 3
```

Expect **47 passed, 52 skipped and 1 xfailed** in Chromium. That was the result on December 16, 2026, in 72 seconds.

- The **52 skipped** tests create data or need prepared accounts, so they never run against the shared demo.
- The **1 xfailed** test is a known OrangeHRM defect, [BUG-ORANGEHRM-001](../bug-reports/BUG-ORANGEHRM-001-nonexistent-employee-returns-422-instead-of-404.md).

Anyone can change the demo's data and settings, so a failure there isn't always a product defect. See [how to read the results](../knowledge-base/reading-results.md).

## Run against a local OrangeHRM

This runs every test, including the 52 skipped above. Follow [Set up OrangeHRM locally](local-setup.md) once, then use the same command. Expect **98 passed and 2 xfailed** in Chromium.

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
python -m pytest -n 3            # fixed worker count (recommended)
python -m pytest -n auto         # one worker per CPU core (pytest-xdist)
```

Prefer a fixed, small worker count (`-n 3` is what CI uses) over `-n auto`. The
suite runs against the live public OrangeHRM demo, not a local server — `-n auto`
on a many-core machine launches that many concurrent browsers against the shared
demo site and reliably causes `Page.goto` timeouts. A fixed small number gets most
of the speedup without overloading it.

## Browser

No `--browser` is set in `pytest.ini`, so pytest-playwright defaults to chromium. CI runs a matrix across all three engines (see `.github/workflows/playwright-python.yml`); locally, override or add browsers with:

```powershell
python -m pytest --browser firefox
python -m pytest --browser webkit
python -m pytest --browser chromium --browser firefox   # both
python -m pytest --headed                                # watch it run
python -m pytest --headed --slowmo 500                   # slow down for debugging
```

## Failure diagnostics

Already enabled by default via `addopts` (`--tracing=retain-on-failure`, `--video=retain-on-failure`, `--screenshot=only-on-failure`, plus 2 reruns on transient failures). To see more on a stubborn failure:

```powershell
python -m pytest --tracing on                # always capture trace, not just on failure
python -m pytest --reruns 0                  # disable auto-retry to see the real first failure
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

## Outputs

| Path | Contents |
|---|---|
| `artifacts/reports/orangehrm_report.html` | Self-contained HTML report (open after a run) |
| `artifacts/reports/junit.xml` | JUnit XML for CI consumption |
| `artifacts/screenshots/` | `FAILED_*.png` captured on any test failure |
| `artifacts/test-results/` | Playwright traces/videos (`retain-on-failure`) |
| `evidence/screenshots/<REQ-ID>/` | Portfolio evidence from `@pytest.mark.evidence` tests |
