# OrangeHRM PyCharm QA Project

**Reviewing this project? Start with the [Test Knowledge Base](docs/knowledge-base/README.md).** It explains every automated test in plain language, what its results mean, and the defects the suite found.

## Project Purpose

This is a PyCharm-ready QA portfolio project for testing the OrangeHRM demo site using:

- Python
- pytest
- Playwright
- pytest-html
- Manual QA documentation
- Screenshot evidence

The project is structured so you can open the root folder directly in PyCharm and run tests from the `tests/` folder.

---

## Folder Structure

```text
orangehrm-pycharm-qa-project/
│
├── pages/                      # Page Object Model files
├── tests/                      # Pytest test files
│   └── api/                    # API tests (no browser): auth, contract, validation, CRUD, roles
├── postman/                    # Postman API suite, user-story and API reference collections, specs, local environment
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
│   ├── jira/
│   ├── test-scenarios/
│   ├── test-cases/
│   ├── traceability/
│   ├── bug-reports/
│   ├── test-execution/
│   └── exploratory-testing/
│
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

From the PyCharm terminal:

```powershell
python -m pytest
```

Or right-click the `tests/` folder and choose **Run pytest in tests**.

This runs against the public OrangeHRM demo, where tests that change data are skipped. To run every test, [set up OrangeHRM locally](docs/test-execution/local-setup.md).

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
