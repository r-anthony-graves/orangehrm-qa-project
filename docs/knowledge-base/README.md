# Test Knowledge Base

This knowledge base explains every automated test in the project in plain language: what it checks, why it matters, and what its result tells you.

The application under test is [OrangeHRM](https://www.orangehrm.com/), an open-source HR system. The tests drive it through the browser and through its REST API, using Python, pytest and Playwright.

## Results at a glance

54 tests produce 100 results, because some tests run once for each of several inputs. Last full run: **December 16, 2026**, on Windows 11.

| Tests | Public demo | Local OrangeHRM 5.9.1 |
|---|---|---|
| Browser, Chromium | 26 passed, 5 skipped | 31 passed |
| Browser, Firefox | 26 passed, 5 skipped | 31 passed |
| Browser, WebKit | 26 passed, 5 skipped | 31 passed |
| API | 21 passed, 47 skipped, 1 expected failure | 67 passed, 2 expected failures |

- **Expected failures** are two real OrangeHRM defects this project found and documented. See the [case studies](case-studies.md).
- **Skipped** tests create data or need prepared accounts, so they never run against the shared public demo. They all run locally.

A separate full run against the demo later the same day gave the same results in Chromium: 47 passed, 52 skipped and 1 expected failure, in 72 seconds.

New to test reports? Start with [how to read the results](reading-results.md).

## Run it yourself

- **Against the public demo:** install the project and run `python -m pytest -n 3`. No other setup is needed. See [run options](../test-execution/run-options.md#run-against-the-public-demo).
- **Against your own copy:** [set up OrangeHRM locally](../test-execution/local-setup.md) to run every test, including those that change data.

## Best places to start

| If you want to see | Read |
|---|---|
| Real defects found, and how a misleading test failure was diagnosed | [Case studies](case-studies.md) |
| A business process tested across two users | [Employee applies for leave, supervisor approves](employees-and-leave.md#supervisor-approves-an-employees-leave-request) |
| Access control tested for seven roles | [API roles and permissions](api-roles.md) |
| A full create, read, update and delete cycle that proves each step | [Employee lifecycle](api-validation-and-data.md#employee-full-lifecycle) |

## All pages

| Page | Tests | Covers |
|---|---:|---|
| [Login, dashboard and navigation](login-and-navigation.md) | 8 | Signing in and out, the dashboard, opening modules |
| [Admin users](admin-users.md) | 5 | Searching for and creating system users |
| [Employees and leave](employees-and-leave.md) | 3 | Editing personal details, the leave approval workflow |
| [Recruitment](recruitment.md) | 5 | Candidate search, validation, adding candidates |
| [Requirement evidence](requirement-evidence.md) | 8 | Screenshots that back up each requirement |
| [API access and response format](api-access-and-format.md) | 8 | Authentication, response structure, paging, filtering |
| [API validation and data](api-validation-and-data.md) | 9 | Bad input, business rules, data lifecycles |
| [API roles and permissions](api-roles.md) | 8 | What each role can and can't see |

## How to read an entry

- **Checks:** what the test does and looks for.
- **Why it matters:** the problem it would catch.
- **Pass means / Fail means:** what each result tells you.
- **Limits:** what a pass does *not* prove, where that's easy to misread.
- **Latest result:** from the run above.

Each entry also names the test function, the manual test case (`TC-...`) and the requirement (`REQ-...`), where it has them. Those IDs lead to the [test cases](../test-cases/orangehrm-test-cases.md), [requirements](../requirements/orangehrm-requirements.md) and [traceability matrix](../traceability/requirements-traceability-matrix.md).

## What isn't covered

- **Saving a new employee through the browser form.** The form and its required fields are checked, and employee creation is covered through the API.
- **Performance, accessibility and security scanning.** The role tests cover permissions, but they aren't a security assessment.
- **Visual layout.** Screenshots are captured for a person to review. No test compares them automatically.
- **Linux.** The results above are from Windows. The repository has a GitHub Actions workflow for Linux, but it's currently turned off.

## Keeping this up to date

`python scripts/check_knowledge_base.py` fails if a test has no entry, an entry describes a test that no longer exists, an entry is missing a section, or a link is broken. It can't tell whether an explanation or a result is still correct, so review those when a test changes.
