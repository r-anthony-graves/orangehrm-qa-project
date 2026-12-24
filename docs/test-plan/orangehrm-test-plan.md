# OrangeHRM Test Plan

## Document Purpose

This plan says what is tested in OrangeHRM, how, where, and what is left out. The [testing process page](https://github.com/r-anthony-graves/orangehrm-qa-project/blob/master/README.md#testing-process) shows how it connects to the user stories, test cases and results.

## Project Overview

OrangeHRM is an open-source HR system. The project tests OrangeHRM 5.9.1 through its browser screens and its REST API, with automated tests backed by written requirements and test cases. It also tests [OrangeHRM-Python](https://github.com/r-anthony-graves/orangehrm-python), the port that replaces the PHP app, with the same suite.

Tools: Python, pytest, Playwright, pytest-html and Postman.

## Test Objectives

- Confirm that each business task works from start to finish, such as hiring a person or approving leave.
- Confirm that people see and change only what their role allows.
- Confirm that wrong or missing input is refused, and nothing is saved.
- Find defects, and report them so that someone else can reproduce them.
- Keep every requirement linked to its test cases, results and defects.
- Confirm that OrangeHRM-Python can replace the PHP app: it meets the same API requirements, answers the same requests the same way, and doesn't get worse between runs.

## Scope

### In Scope

- All 12 modules: Admin, PIM, Leave, Time, Recruitment, My Info, Performance, Dashboard, Directory, Maintenance, Claim and Buzz
- Signing in and out, and refused access
- Every role: administrator, supervisor, employee, project admin, hiring manager, interviewer and reviewer
- Required fields, formats, limits and duplicate records
- Ordinary human mistakes, such as clicking twice, typing slips and working from an old screen
- The REST API: sign-in, response format, validation, data changes and role limits
- OrangeHRM-Python (Epic 19): A/B parity with the PHP app for reads, role access and refused requests; the API tests on the port; regression against an accepted baseline

### Out of Scope

- Performance and load testing
- Penetration testing. Role checks are functional, and don't look for ways to break in.
- Direct checks of the database
- Mobile apps
- Writes in the A/B parity tests: they send only reads and refused requests, so neither app changes
- Values in the A/B parity tests: ids, dates, names and totals differ between installations, so only status, content type and shape are compared
- Paid OrangeHRM features
- Email, LDAP sign-in and team-chat notifications, which need other servers. At most, their forms are checked.

## Test Approach

Testing is based on risk. Work that affects people's pay, leave, personal data or access gets the deepest tests, including what must be refused.

- **Through the browser,** tests do a task the way a person would, then check the outcome, often as a second person. For example, an employee asks for leave, a supervisor approves it, and the employee sees it approved.
- **Through the API,** tests check rules that are slow or impossible to check on screen, such as which records each role can read.
- **Tests that change data make their own** where they can, and undo what they changed, so tests don't disturb each other.
- **Against the port, three layers.** Conformance runs the REST API tests and the API Suite collection on the port alone. A/B parity (`-m parity`) sends the same request to both apps and compares the answers; a difference that is understood goes in the [register](../parity/known-differences.md), and two tests prove the comparison can fail. Port regression (`scripts/regression.py run port`) runs the whole suite on a freshly seeded port and compares it with an accepted baseline. See [testing two apps](../test-execution/dual-target.md).
- **A known defect keeps its failing test.** The test is marked as an expected failure, and reports it when the defect is fixed.

## Test Types

| Test type | Purpose |
|---|---|
| Functional | Confirm that a task works and its result is saved. |
| Negative and validation | Confirm that wrong or missing input is refused with a clear message. |
| Boundary | Check values at the edge of what's allowed. |
| Security | Check sign-in, refused access and role limits. |
| Navigation and UI | Confirm that every screen opens and shows the right controls. |
| Regression | Run the whole suite again after a change. On the port, compare the run with the accepted baseline. |
| Parity (A/B) | Send the same request to PHP OrangeHRM and OrangeHRM-Python, and compare status, content type and shape. |
| Exploratory | Look for problems without a script. Five [charters](../exploratory-testing/exploratory-charters.md) are written, but no session has been recorded yet. |

## Test Environment

| Target | Used for | Data |
|---|---|---|
| Local OrangeHRM 5.9.1 on Windows 11 | Every test. This is the main target. | Prepared accounts and records |
| OrangeHRM-Python, local and seeded | Conformance, regression and, with the PHP app beside it, A/B parity. | Prepared accounts and records, on a fresh database for each regression run |
| OrangeHRM 5.9.1 (PHP) as the reference, built with `scripts/php_reference.py` | The original that the port is compared with. | The same prepared data |
| OrangeHRM's public demo | Read-only checks. Tests that change data are skipped there. | Shared by everyone, so it can change at any time |

The full suite runs in Chromium. The core browser tests also ran in Firefox and WebKit. The full-site tests have only been run in Chromium.

Sign-in details come from a local `.env` file that is never committed. Without it, the tests use the demo's published account.

## Test Organization

Every test belongs to one group, named after the role whose work it checks, so a small part can be run on its own. See [Run by role](../test-execution/run-options.md#run-by-role).

## Entry Criteria

- OrangeHRM is running, and its sign-in page opens.
- The Python packages and Playwright's browsers are installed.
- For the port: a fresh OrangeHRM-Python is running. For A/B parity, the PHP app is running too, and both are seeded.
- For the full suite, the [prepared data](../database/seed-data.md) is loaded with `scripts/seed_local_data.py`.
- Each requirement has acceptance criteria and at least one test case.

## Exit Criteria

- Every test case has a result: passed, failed or not verified.
- Every failure has a defect report, or is explained and fixed.
- Any test that needed a retry has been looked at.
- The traceability matrix and execution summary match the last run.
- For the port: no unexpected failure against the baseline, and no difference in the A/B parity run that isn't in the known-differences register.

## Test Execution

Start OrangeHRM ([setup](../test-execution/local-setup.md)), then run everything from the repository root:

```powershell
python -m pytest -n 4 --dist loadgroup
```

Run one role's tests:

```powershell
python -m pytest -m employee -n 4 --dist loadgroup
```

A/B parity needs both apps (see [testing two apps](../test-execution/dual-target.md)):

```powershell
python scripts/regression.py run port --php-url http://localhost:8080 -m parity
```

To choose tests by name and watch them run, use the [test runner page](../test-execution/test-runner.md). All options are in [run options](../test-execution/run-options.md).

## Test Evidence

| Path | What it holds |
|---|---|
| `artifacts/reports/` | The HTML and JUnit reports of the last run |
| `artifacts/screenshots/` | A screenshot of each failure |
| `evidence/screenshots/` | Screenshots taken for a requirement, in a folder named after it |

These files are created by each run and aren't committed.

## Test Deliverables

- [Requirements](../requirements/orangehrm-requirements.md) with user stories and acceptance criteria
- [Test scenarios](../test-scenarios/test-scenarios.md) and [test cases](../test-cases/orangehrm-test-cases.md)
- [Traceability matrix](../traceability/requirements-traceability-matrix.md)
- [Execution summary](../test-execution/test-execution-summary.md)
- [Defect reports](../bug-reports/README.md)
- [Test knowledge base](../knowledge-base/README.md), which explains each test and its limits
- The testing process page, built from these documents

## Risks and Mitigations

| Risk | Mitigation |
|---|---|
| The public demo is slow, down or changed by someone else. | Use local OrangeHRM as the main target, and only read from the demo. |
| A test leaves data behind and disturbs another. | Each test removes what it made, even when it fails. |
| A screen changes and many tests break. | Shared page objects hold the screen details, so one fix is enough. |
| A retry hides a real problem. | Failed tests aren't retried, so a test that fails only sometimes is seen and fixed. |
| The port and the original differ in a way the tests don't compare. | A/B parity compares shape, not values, so the API tests also run on the port. Differences that are accepted are written in the register with a reason. |
| A test passes without proving much. | The knowledge base states each test's limits. |

## Defect Management

Each defect gets a report in `docs/bug-reports/` with steps to reproduce, expected and actual results, severity, and the requirement and test case it belongs to. Its test stays in the suite as an expected failure until the defect is fixed.

## Roles and Responsibilities

This is a one-person project. Ray Graves is responsible for the requirements, tests, results and defect reports. No second person has reviewed the layout screenshots, so that test case is marked "Not verified".
