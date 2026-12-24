# OrangeHRM Test Automation Portfolio

Automated browser and API tests for [OrangeHRM](https://www.orangehrm.com/), an open-source HR system, with the QA documents behind them. The suite covers all 12 OrangeHRM modules and has found ten defects.

**Tools:** Python, pytest, Playwright, Postman

> **Designed for a local setup.** The tests are meant to run against your own copy of OrangeHRM, because most of them create, change and delete data. Without one, they run against OrangeHRM's public demo, where 498 of the 546 results are skipped. [Set up OrangeHRM locally](docs/test-execution/local-setup.md) to run everything.

## Results

205 tests produce 546 results, because some run once for each of several inputs. Last full run: December 17, 2026, in Chromium against a local OrangeHRM 5.9.1.

| Passed | Failed unexpectedly | Expected failures |
|---:|---:|---:|
| 532 | 0 | 14 |

The expected failures come from the ten defects below. Some defects are checked in more than one place. If a defect is fixed, its test reports it.

## Testing two apps

The same suite tests the original OrangeHRM (PHP) and its Python port, [OrangeHRM-Python](https://github.com/r-anthony-graves/orangehrm-python): conformance on each, parity between them, and regression on the port. How to run it and what is done so far: [dual-target.md](docs/test-execution/dual-target.md).

## Testing process

[Follow one user story on the testing process page](https://r-anthony-graves.github.io/orangehrm-qa-project/), from its requirement and the test plan to the test case, the result and the defect it found. The page also lists every story, requirement, test case and defect. [How it is made](docs/test-execution/testing-process-page.md)

[![The testing process page, following one user story to a test result that found a defect](docs/test-execution/images/testing-process-page.png)](https://r-anthony-graves.github.io/orangehrm-qa-project/)

## Test runner

I also built a local web page for choosing tests by plain-English name, running them and watching the results arrive. It starts with `python -m runner`. [How it works](docs/test-execution/test-runner.md)

[![The test runner page during a run: 6 of 18 results are in, and tests are marked Passed, Running or Waiting](docs/test-execution/images/test-runner.png)](docs/test-execution/test-runner.md)

## Defects found

| Defect | Severity |
|---|---|
| [An incomplete API request erases an employee's job details and reports success](docs/bug-reports/BUG-ORANGEHRM-002-malformed-json-body-silently-treated-as-empty.md) | High |
| [A double-click on Save saves the record twice, so an expense can be paid twice](docs/bug-reports/BUG-ORANGEHRM-006-double-clicking-save-creates-duplicate-records.md) | High |
| [Saving from an old screen erases another person's change](docs/bug-reports/BUG-ORANGEHRM-007-saving-from-an-old-screen-erases-another-change.md) | High |
| [An education record can't be deleted from an employee's profile](docs/bug-reports/BUG-ORANGEHRM-003-education-record-cannot-be-deleted.md) | Medium |
| [A membership saved without an amount can't be edited](docs/bug-reports/BUG-ORANGEHRM-004-membership-without-amount-cannot-be-edited.md) | Medium |
| [An organization unit saved with only a name can't be edited](docs/bug-reports/BUG-ORANGEHRM-005-organization-unit-without-description-cannot-be-edited.md) | Medium |
| [An employee import drops values it can't read and reports success](docs/bug-reports/BUG-ORANGEHRM-008-employee-import-drops-unreadable-values.md) | Medium |
| [The API gives the wrong error for an employee who doesn't exist](docs/bug-reports/BUG-ORANGEHRM-001-nonexistent-employee-returns-422-instead-of-404.md) | Low |
| [An emoji in a name causes a server error](docs/bug-reports/BUG-ORANGEHRM-009-emoji-in-a-name-causes-a-server-error.md) | Low |
| [A birth date in the future is accepted](docs/bug-reports/BUG-ORANGEHRM-010-future-birth-date-is-accepted.md) | Low |

## Where to look first

| If you want to see | Read |
|---|---|
| How problems are investigated, including one that wasn't a product bug | [Case studies](docs/knowledge-base/case-studies.md) |
| A business process tested across three people | [A performance review from start to finish](docs/knowledge-base/claims-and-performance.md#a-performance-review-from-start-to-finish) |
| How it copes with ordinary mistakes, such as clicking twice | [Human error tests](docs/knowledge-base/human-error.md) and [leave rules](docs/requirements/leave-rules.md) |
| Access control | [API tests for each role](docs/knowledge-base/api-roles.md) and [screens blocked by role](docs/knowledge-base/site-wide-checks.md#specialists-reach-only-their-own-screens) |
| What each test checks, and what it doesn't prove | [Test knowledge base](docs/knowledge-base/README.md) |
| Requirements linked to tests and results | [Traceability matrix](docs/traceability/requirements-traceability-matrix.md) |
| Test code | [Full-site tests](tests/site/), [API tests](tests/api/), [page objects](pages/) and the [test runner](runner/) |

## Try it

For the full suite, [set up OrangeHRM locally](docs/test-execution/local-setup.md) first.

For a quick look without that setup, run the few tests that are safe on OrangeHRM's public demo. You need Git and Python 3.10 or newer.

```powershell
git clone https://github.com/r-anthony-graves/orangehrm-qa-project.git
cd orangehrm-qa-project
python -m pip install -r requirements.txt
python -m playwright install
python -m pytest -n 3
```

Expect about 47 passed, 498 skipped and 1 expected failure. The skipped tests aren't broken: they change data or need prepared accounts, so they only run locally.

## Limits

- The full-site tests have only been run in Chromium. The earlier browser tests also pass in Firefox and WebKit.
- Email, LDAP sign-in and team-chat notifications need other servers, so at most their forms are checked.
- The tests are run by hand. There is no CI.

The knowledge base lists [everything that isn't covered](docs/knowledge-base/README.md#what-isnt-covered).

---

## Folder Structure

```text
orangehrm-pycharm-qa-project/
│
├── pages/                      # Page Object Model files
├── tests/                      # Pytest test files
│   ├── api/                    # API tests (no browser): auth, contract, validation, CRUD, roles
│   └── site/                   # Full-site browser tests for every module (local OrangeHRM only)
├── postman/                    # Postman collections (local suites, plus a read-only demo smoke for Postman cloud), specs, environments
├── runner/                     # Test runner page: choose, run and watch tests in a browser (python -m runner)
├── process_page/               # Builds the testing process page, docs/index.html (python -m process_page)
├── utils/                      # Screenshot/helper functions
├── artifacts/                  # Automation outputs
│   ├── screenshots/
│   ├── reports/
│   └── test-results/
├── evidence/                   # Manual QA evidence
│   ├── screenshots/
│   └── screen-recordings/
├── docs/                       # QA portfolio documentation
│   ├── knowledge-base/         # Every automated test explained, with results and case studies
│   ├── requirements/
│   ├── scope/
│   ├── test-plan/
│   ├── test-scenarios/
│   ├── test-cases/
│   ├── traceability/
│   ├── bug-reports/
│   ├── test-execution/
│   └── exploratory-testing/
│
├── .run/                       # PyCharm run configurations, one per role group
├── conftest.py                 # Pytest fixtures and failure screenshot hook
├── pytest.ini                  # Pytest configuration (markers, reports, browser)
├── requirements.txt            # Pinned Python dependencies
├── setup-pycharm-project.ps1   # One-shot venv + dependency setup script
├── .env.example                # Example test credentials and base URL
└── README.md
```

---

## Project Configuration

Tooling is configured through:

- **`pytest.ini`**: Test configuration — markers, HTML/JUnit reports, browser
  selection, Playwright tracing/video/screenshot capture, and log formatting.
- **`requirements.txt`**: Pinned Python dependencies for reproducible runs.
- **`.env`** (copied from `.env.example`): Base URL and login credentials, loaded
  by `conftest.py` via `python-dotenv`.

See `pytest.ini` for the full test configuration details.


---

## PyCharm Setup Steps

### 1. Open the Project

1. Open PyCharm.
2. Select **File > Open**.
3. Choose the `orangehrm-pycharm-qa-project` folder.
4. Click **OK** or **Open**.

### 2. Create a Virtual Environment

In PyCharm:

1. Go to **File > Settings**.
2. Select **Project > Python Interpreter**.
3. Click **Add Interpreter**.
4. Choose **Virtualenv Environment**.
5. Select Python 3.10 or newer.
6. Apply changes.

Or use the PyCharm terminal:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```powershell
python -m pip install -r requirements.txt
python -m playwright install
```

Steps 2 and 3 can be run in one shot with the helper script:

```powershell
.\setup-pycharm-project.ps1
```

Optionally copy `.env.example` to `.env` to override the base URL or credentials
(the defaults target the public OrangeHRM demo site):

```powershell
Copy-Item .env.example .env
```

### 4. Run Tests

The tests are designed for a local OrangeHRM, so [set that up](docs/test-execution/local-setup.md) and start it first. Without it, most tests are skipped.

Then choose a configuration from PyCharm's run menu: `0 All tests`, or one role at a time, such as `3 Supervisor` or `4 Employee`.

Or use the PyCharm terminal:

```powershell
python -m pytest -n 4 --dist loadgroup               # every test
python -m pytest -m employee -n 4 --dist loadgroup   # one role
```

To choose and watch tests in a browser instead, use the [test runner page](docs/test-execution/test-runner.md): `python -m runner`.

[Run by role](docs/test-execution/run-options.md#run-by-role) lists the groups and how long each takes.

---

## Screenshot Evidence

Requirement evidence screenshots are grouped by requirement ID:

```text
evidence/screenshots/
├── REQ-1.1/
├── REQ-1.2/
├── REQ-2.1/
└── ...
```

Each screenshot filename includes the related test case ID and evidence description, for example:

```text
evidence/screenshots/REQ-1.1/tc-login-001_dashboard_after_valid_login_20260622_153000.png
```

Failure-only automation screenshots are saved separately:

```text
artifacts/screenshots/
```

---

## Artifacts Created

Running `python -m pytest` creates automation artifacts and QA evidence:

| Path | Purpose |
|---|---|
| `artifacts/reports/orangehrm_report.html` | HTML report with test results. |
| `artifacts/test-results/` | Playwright runtime output from test execution. |
| `artifacts/screenshots/` | Automatic screenshots for failed tests. |
| `evidence/screenshots/<Requirement ID>/` | Requirement-based screenshot evidence for the QA portfolio. |
| `evidence/screen-recordings/` | Optional manual screen recording evidence. |

Use `artifacts/` for automation output and `evidence/` for portfolio evidence tied to requirements and test cases.

---

## HTML Test Report

After running tests, the HTML report is generated here:

```text
artifacts/reports/orangehrm_report.html
```

Open this file in your browser to review test results.

---

## Main QA Documents

- [`docs/knowledge-base/`](docs/knowledge-base/README.md)
- [`docs/test-execution/local-setup.md`](docs/test-execution/local-setup.md)
- [`docs/test-execution/test-execution-summary.md`](docs/test-execution/test-execution-summary.md)
- `docs/test-plan/orangehrm-test-plan.md`
- `docs/test-scenarios/test-scenarios.md`
- `docs/test-cases/orangehrm-test-cases.md`
- `docs/traceability/requirements-traceability-matrix.md`

---

## Recommended Portfolio Workflow

1. Review requirements.
2. Review test scenarios.
3. Execute test cases.
4. Capture screenshots.
5. Record defects.
6. Update the traceability matrix.
7. Write the test execution summary.
