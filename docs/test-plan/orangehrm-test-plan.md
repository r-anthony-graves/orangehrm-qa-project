# OrangeHRM Test Plan

## Document Purpose

This plan says what is tested in OrangeHRM, how, where, and what is left out. The [testing process page](https://github.com/r-anthony-graves/orangehrm-qa-project/blob/master/README.md#testing-process) shows how it connects to the user stories, test cases and results.

## Project Overview

OrangeHRM is an open-source HR system. The project tests OrangeHRM 5.9.1 through its browser screens and its REST API, with automated tests backed by written requirements and test cases.

Tools: Python, pytest, Playwright, pytest-html and Postman.

## Test Objectives

- Confirm that each business task works from start to finish, such as hiring a person or approving leave.
- Confirm that people see and change only what their role allows.
- Confirm that wrong or missing input is refused, and nothing is saved.
- Find defects, and report them so that someone else can reproduce them.
- Keep every requirement linked to its test cases, results and defects.

## Scope

### In Scope

- All 12 modules: Admin, PIM, Leave, Time, Recruitment, My Info, Performance, Dashboard, Directory, Maintenance, Claim and Buzz
- Signing in and out, and refused access
- Every role: administrator, supervisor, employee, project admin, hiring manager, interviewer and reviewer
- Required fields, formats, limits and duplicate records
- Ordinary human mistakes, such as clicking twice, typing slips and working from an old screen
- The REST API: sign-in, response format, validation, data changes and role limits

### Out of Scope

- Performance and load testing
- Penetration testing. Role checks are functional, and don't look for ways to break in.
- Direct checks of the database
- Mobile apps
- Paid OrangeHRM features
- Email, LDAP sign-in and team-chat notifications, which need other servers. At most, their forms are checked.

## Test Approach

Testing is based on risk. Work that affects people's pay, leave, personal data or access gets the deepest tests, including what must be refused.

- **Through the browser,** tests do a task the way a person would, then check the outcome, often as a second person. For example, an employee asks for leave, a supervisor approves it, and the employee sees it approved.
- **Through the API,** tests check rules that are slow or impossible to check on screen, such as which records each role can read.
- **Tests that change data make their own** where they can, and undo what they changed, so tests don't disturb each other.
- **A known defect keeps its failing test.** The test is marked as an expected failure, and reports it when the defect is fixed.

## Test Types

| Test type | Purpose |
|---|---|
| Functional | Confirm that a task works and its result is saved. |
| Negative and validation | Confirm that wrong or missing input is refused with a clear message. |
| Boundary | Check values at the edge of what's allowed. |
| Security | Check sign-in, refused access and role limits. |
| Navigation and UI | Confirm that every screen opens and shows the right controls. |
| Regression | Run the whole suite again after a change. |
| Exploratory | Look for problems without a script. Five [charters](../exploratory-testing/exploratory-charters.md) are written, but no session has been recorded yet. |

## Test Environment

| Target | Used for | Data |
|---|---|---|
| Local OrangeHRM 5.9.1 on Windows 11 | Every test. This is the main target. | Prepared accounts and records |
| OrangeHRM's public demo | Read-only checks. Tests that change data are skipped there. | Shared by everyone, so it can change at any time |

The full suite runs in Chromium. The core browser tests also ran in Firefox and WebKit. The full-site tests have only been run in Chromium.

Sign-in details come from a local `.env` file that is never committed. Without it, the tests use the demo's published account.

## Test Organization

Every test belongs to one group, named after the role whose work it checks, so a small part can be run on its own. See [Run by role](../test-execution/run-options.md#run-by-role).

## Entry Criteria

- OrangeHRM is running, and its sign-in page opens.
- The Python packages and Playwright's browsers are installed.
- For the full suite, the [prepared data](../database/seed-data.md) is loaded with `scripts/seed_local_data.py`.
- Each requirement has acceptance criteria and at least one test case.

## Exit Criteria

- Every test case has a result: passed, failed or not verified.
- Every failure has a defect report, or is explained and fixed.
- Any test that needed a retry has been looked at.
- The traceability matrix and execution summary match the last run.

## Test Execution

Start OrangeHRM ([setup](../test-execution/local-setup.md)), then run everything from the repository root:

```powershell
python -m pytest -n 4 --dist loadgroup
```

Run one role's tests:

```powershell
python -m pytest -m employee -n 4 --dist loadgroup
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
| A test passes without proving much. | The knowledge base states each test's limits. |

## Defect Management

Each defect gets a report in `docs/bug-reports/` with steps to reproduce, expected and actual results, severity, and the requirement and test case it belongs to. Its test stays in the suite as an expected failure until the defect is fixed.

## Roles and Responsibilities

This is a one-person project. Ray Graves is responsible for the requirements, tests, results and defect reports. No second person has reviewed the layout screenshots, so that test case is marked "Not verified".
