# Test Knowledge Base

This knowledge base explains every automated test in the project in plain language: what it checks, why it matters, and what its result tells you.

The application under test is [OrangeHRM](https://www.orangehrm.com/), an open-source HR system. The tests drive it through the browser and through its REST API, using Python, pytest and Playwright.

## Results at a glance

205 tests produce 546 results, because some tests run once for each of several inputs. Last full run: **December 17, 2026**, on Windows 11.

| Tests | Public demo | Local OrangeHRM 5.9.1 |
|---|---|---|
| Browser, Chromium | 26 passed, 5 skipped | 31 passed |
| Browser, Firefox | 26 passed, 5 skipped | 31 passed |
| Browser, WebKit | 26 passed, 5 skipped | 31 passed |
| API | 21 passed, 47 skipped, 1 expected failure | 67 passed, 2 expected failures |
| Full-site browser tests, Chromium | Not run there (they change data) | 434 passed, 12 expected failures |

- **Expected failures** come from ten real OrangeHRM defects this project found and documented. Some defects are checked in more than one place. See the [bug reports](../bug-reports/README.md) and [case studies](case-studies.md).
- **Full-site tests** cover all 12 OrangeHRM modules. They were run in Chromium only.
- **Skipped** tests create data or need prepared accounts, so they never run against the shared public demo. They all run locally.

A separate full run against the demo later the same day, before the full-site tests were added, gave the same results in Chromium: 47 passed, 52 skipped and 1 expected failure, in 72 seconds.

New to test reports? Start with [how to read the results](reading-results.md).

## Run it yourself

The suite is designed for a local OrangeHRM, because most tests change data.

- **Against your own copy (recommended):** [set up OrangeHRM locally](../test-execution/local-setup.md) to run every test, or [one role at a time](../test-execution/run-options.md#run-by-role).
- **Against the public demo (quick look):** install the project and run `python -m pytest -n 3`. 498 of the 546 results are skipped there. See [run options](../test-execution/run-options.md#run-against-the-public-demo).

## Best places to start

| If you want to see | Read |
|---|---|
| Real defects found, and how a misleading test failure was diagnosed | [Case studies](case-studies.md) |
| Every module covered, screen by screen | [Site-wide checks](site-wide-checks.md) |
| A business process tested across three users | [A performance review from start to finish](claims-and-performance.md#a-performance-review-from-start-to-finish) |
| A business process tested across two users | [Employee applies for leave, supervisor approves](employees-and-leave.md#supervisor-approves-an-employees-leave-request) |
| How it copes with ordinary mistakes, such as clicking twice | [Human error](human-error.md) |
| Access control tested for seven roles | [API roles and permissions](api-roles.md) |
| What project admins, hiring managers, interviewers and reviewers can open | [Specialists reach only their own screens](site-wide-checks.md#specialists-reach-only-their-own-screens) |
| A full create, read, update and delete cycle that proves each step | [Employee lifecycle](api-validation-and-data.md#employee-full-lifecycle) |

## All pages

| Page | Tests | Covers |
|---|---:|---|
| [Login, dashboard and navigation](login-and-navigation.md) | 8 | Signing in and out, the dashboard, opening modules |
| [Admin users](admin-users.md) | 5 | Searching for and creating system users |
| [Employees and leave](employees-and-leave.md) | 3 | Editing personal details, the leave approval workflow |
| [Recruitment](recruitment.md) | 5 | Candidate search, validation, adding candidates |
| [Site-wide checks, sign-in and dashboard](site-wide-checks.md) | 13 | Every screen opens, dashboard, menus, screen access |
| [Employee records](employee-records.md) | 25 | Adding, searching and importing employees, profile sections |
| [Shared lists and settings](shared-lists-and-settings.md) | 21 | 23 lists, user accounts, organization and system settings |
| [Leave management](leave-management.md) | 11 | Rejecting, cancelling and assigning leave, entitlements |
| [Time and attendance](time-and-attendance.md) | 15 | Timesheets, projects, reports, attendance, project admins |
| [Claims and performance](claims-and-performance.md) | 14 | Expense claims, performance reviews, trackers, reviewers |
| [Hiring process](hiring-process.md) | 13 | Vacancies, hiring steps, public applications, hiring managers, interviewers |
| [Human error](human-error.md) | 30 | Double-clicks, typing slips, leave limits, old screens, wrong choices and files |
| [Directory, Buzz and Maintenance](directory-buzz-maintenance.md) | 9 | Employee directory, news feed, purging personal data |
| [Requirement evidence](requirement-evidence.md) | 8 | Screenshots that back up each requirement |
| [API access and response format](api-access-and-format.md) | 8 | Authentication, response structure, paging, filtering |
| [API validation and data](api-validation-and-data.md) | 9 | Bad input, business rules, data lifecycles |
| [API roles and permissions](api-roles.md) | 8 | What each role can and can't see |
| [A/B parity](ab-parity.md) | 7 | The same requests to PHP OrangeHRM and OrangeHRM-Python, answers compared |

## How to read an entry

- **Checks:** what the test does and looks for.
- **Why it matters:** the problem it would catch.
- **Pass means / Fail means:** what each result tells you.
- **Limits:** what a pass does *not* prove, where that's easy to misread.
- **Latest result:** from the run above.

Each entry also names the test function, the manual test case (`TC-...`) and the requirement (`REQ-...`), where it has them. Those IDs lead to the [test cases](../test-cases/orangehrm-test-cases.md), [requirements](../requirements/orangehrm-requirements.md) and [traceability matrix](../traceability/requirements-traceability-matrix.md).

## What isn't covered

- **Anything that needs another system.** Sending email, signing in through LDAP or another provider, and team-chat notifications need servers the local setup doesn't have. Only their forms are checked.
- **Changes that would affect everyone at once.** Publishing a new theme, switching the language, and changing the work week or leave period aren't tested.
- **Some steps within covered modules.** Examples are paying an approved claim, translating a language package, half-day leave, and pictures or videos in Buzz. The **Limits** notes say what each test leaves out.
- **Full-site tests in Firefox and WebKit.**
- **Performance, accessibility and security scanning.** The role tests cover permissions, but they aren't a security assessment.
- **Visual layout.** Screenshots are captured for a person to review. No test compares them automatically.
- **Linux.** The results above are from Windows. There is no automated run on Linux or anywhere else.

## Keeping this up to date

`python scripts/check_knowledge_base.py` fails if a test has no entry, an entry describes a test that no longer exists, an entry is missing a section, or a link is broken. It can't tell whether an explanation or a result is still correct, so review those when a test changes.
