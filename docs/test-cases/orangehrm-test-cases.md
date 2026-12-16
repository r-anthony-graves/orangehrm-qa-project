# OrangeHRM Test Cases

## Document Purpose

This document contains detailed QA test cases for the OrangeHRM QA portfolio project. Test cases are based on the requirements and test scenarios.

---

# Epic 1: User Login and Authentication

## TC-LOGIN-001: Verify Valid User Login

| Field | Details |
|---|---|
| Requirement ID | REQ-1.1 |
| Scenario ID | TS-LOGIN-001 |
| Priority | High |
| Test Type | Functional |
| Preconditions | User is on OrangeHRM login page |
| Test Data | Username: Admin, Password: admin123 |
| Screenshot Required | Yes |

### Test Steps

1. Open the OrangeHRM demo site.
2. Enter valid username `Admin`.
3. Enter valid password `admin123`.
4. Click the Login button.
5. Observe the resulting page.

### Expected Result

The system logs in successfully and displays the Dashboard page.

### Actual Result

_To be completed during execution._

### Status

_Not Run_

---

## TC-LOGIN-002: Verify Invalid Login Error

| Field | Details |
|---|---|
| Requirement ID | REQ-1.2 |
| Scenario ID | TS-LOGIN-002 |
| Priority | High |
| Test Type | Negative |
| Preconditions | User is on OrangeHRM login page |
| Test Data | Username: wronguser, Password: wrongpassword |
| Screenshot Required | Yes |

### Test Steps

1. Open the OrangeHRM demo site.
2. Enter invalid username.
3. Enter invalid password.
4. Click the Login button.
5. Observe the validation message.

### Expected Result

The system displays an invalid credentials message and keeps the user on the login page.

### Actual Result

_To be completed during execution._

### Status

_Not Run_

---

## TC-LOGIN-003: Verify Required Username Field

| Field | Details |
|---|---|
| Requirement ID | REQ-1.3 |
| Scenario ID | TS-LOGIN-003 |
| Priority | High |
| Test Type | Validation |
| Preconditions | User is on OrangeHRM login page |
| Test Data | Username: blank, Password: admin123 |
| Screenshot Required | Yes |

### Test Steps

1. Open the OrangeHRM demo site.
2. Leave the username field blank.
3. Enter a password.
4. Click the Login button.

### Expected Result

The system displays a required field message for the username field and does not log in.

### Actual Result

_To be completed during execution._

### Status

_Not Run_

---

## TC-LOGIN-004: Verify Required Password Field

| Field | Details |
|---|---|
| Requirement ID | REQ-1.3 |
| Scenario ID | TS-LOGIN-004 |
| Priority | High |
| Test Type | Validation |
| Preconditions | User is on OrangeHRM login page |
| Test Data | Username: Admin, Password: blank |
| Screenshot Required | Yes |

### Test Steps

1. Open the OrangeHRM demo site.
2. Enter a valid username.
3. Leave the password field blank.
4. Click the Login button.

### Expected Result

The system displays a required field message for the password field and does not log in.

### Actual Result

_To be completed during execution._

### Status

_Not Run_

---

# Epic 2: Dashboard Navigation

## TC-DASH-001: Verify Dashboard Loads After Login

| Field | Details |
|---|---|
| Requirement ID | REQ-2.1 |
| Scenario ID | TS-DASH-001 |
| Priority | High |
| Test Type | Functional |
| Preconditions | User has valid credentials |
| Test Data | Admin / admin123 |
| Screenshot Required | Yes |

### Test Steps

1. Log in using valid credentials.
2. Wait for the Dashboard page to load.
3. Verify the Dashboard heading is visible.
4. Verify dashboard widgets or sections are visible.
5. Verify the side navigation menu is visible.

### Expected Result

Dashboard page loads successfully with visible dashboard content and navigation menu.

### Actual Result

_To be completed during execution._

### Status

_Not Run_

---

## TC-DASH-002: Verify Navigation Menu Access

| Field | Details |
|---|---|
| Requirement ID | REQ-2.2 |
| Scenario ID | TS-DASH-004 |
| Priority | High |
| Test Type | Navigation |
| Preconditions | User is logged in |
| Test Data | Admin / admin123 |
| Screenshot Required | Yes |

### Test Steps

1. Log in using valid credentials.
2. Locate the left navigation menu.
3. Verify Admin, PIM, Leave, Time, Recruitment, and My Info menu items are visible.
4. Click each selected menu item one at a time.
5. Confirm each selected page loads.

### Expected Result

Each selected module page loads correctly and does not display a blank or broken page.

### Actual Result

_To be completed during execution._

### Status

_Not Run_

---

# Epic 3: Employee Management — PIM Module

## TC-PIM-001: Verify PIM Module Opens

| Field | Details |
|---|---|
| Requirement ID | REQ-3.1 |
| Scenario ID | TS-PIM-001 |
| Priority | High |
| Test Type | Navigation |
| Preconditions | User is logged in |
| Test Data | Admin / admin123 |
| Screenshot Required | Yes |

### Test Steps

1. Log in using valid credentials.
2. Click the PIM menu item.
3. Observe the page title and page content.

### Expected Result

The PIM module opens successfully and PIM-related page content is visible.

### Actual Result

_To be completed during execution._

### Status

_Not Run_

---

## TC-PIM-002: Verify Add Employee Page Opens

| Field | Details |
|---|---|
| Requirement ID | REQ-3.1 |
| Scenario ID | TS-PIM-002 |
| Priority | High |
| Test Type | Functional |
| Preconditions | User is logged in and on PIM module |
| Test Data | None |
| Screenshot Required | Yes |

### Test Steps

1. Log in using valid credentials.
2. Open the PIM module.
3. Click Add Employee.
4. Observe the Add Employee form.

### Expected Result

The Add Employee page opens and displays employee name fields and Save button.

### Actual Result

_To be completed during execution._

### Status

_Not Run_

---

## TC-PIM-003: Verify Add New Employee With Required Fields

| Field | Details |
|---|---|
| Requirement ID | REQ-3.1 |
| Scenario ID | TS-PIM-003 |
| Priority | High |
| Test Type | Functional |
| Preconditions | User is logged in and Add Employee page is open |
| Test Data | First Name: QA, Last Name: Tester |
| Screenshot Required | Yes |

### Test Steps

1. Open Add Employee page.
2. Enter first name.
3. Enter last name.
4. Click Save.
5. Observe confirmation or employee profile page.

### Expected Result

The employee record is saved or the system opens the employee profile page after saving.

### Actual Result

_To be completed during execution._

### Status

_Not Run_

---

## TC-PIM-004: Verify Required Employee Fields

| Field | Details |
|---|---|
| Requirement ID | REQ-3.2 |
| Scenario ID | TS-PIM-004 / TS-PIM-005 |
| Priority | High |
| Test Type | Validation |
| Preconditions | User is logged in and Add Employee page is open |
| Test Data | First Name: blank, Last Name: blank |
| Screenshot Required | Yes |

### Test Steps

1. Open Add Employee page.
2. Leave required employee name fields blank.
3. Click Save.
4. Observe field validation messages.

### Expected Result

The system displays validation messages and does not save the employee record.

### Actual Result

_To be completed during execution._

### Status

_Not Run_

---

## TC-PIM-005: Verify Search Employee

| Field | Details |
|---|---|
| Requirement ID | REQ-3.3 |
| Scenario ID | TS-PIM-006 |
| Priority | High |
| Test Type | Functional |
| Preconditions | User is logged in and PIM module is open |
| Test Data | Existing employee name or employee ID |
| Screenshot Required | Yes |

### Test Steps

1. Open PIM module.
2. Open Employee List.
3. Enter employee name or employee ID.
4. Click Search.
5. Observe search results.

### Expected Result

Matching employee records are displayed. If no match exists, a clear no-records message appears.

### Actual Result

_To be completed during execution._

### Status

_Not Run_

---

# Epic 4: Admin User Management

## TC-ADMIN-001: Verify Admin Module Opens

| Field | Details |
|---|---|
| Requirement ID | REQ-4.1 |
| Scenario ID | TS-ADMIN-001 |
| Priority | High |
| Test Type | Navigation |
| Preconditions | User is logged in as Admin |
| Test Data | Admin / admin123 |
| Screenshot Required | Yes |

### Test Steps

1. Log in as Admin.
2. Click Admin in the left navigation menu.
3. Observe the Admin page.

### Expected Result

The Admin module opens and displays system user management content.

### Actual Result

_To be completed during execution._

### Status

_Not Run_

---

## TC-ADMIN-002: Verify System Users List Displays

| Field | Details |
|---|---|
| Requirement ID | REQ-4.1 |
| Scenario ID | TS-ADMIN-002 |
| Priority | High |
| Test Type | Functional |
| Preconditions | User is logged in as Admin and Admin module is open |
| Test Data | None |
| Screenshot Required | Yes |

### Test Steps

1. Open Admin module.
2. Observe system users area.
3. Verify user details such as username, role, employee name, and status appear where available.

### Expected Result

The system users list or search results area displays correctly.

### Actual Result

_To be completed during execution._

### Status

_Not Run_

---

## TC-ADMIN-003: Verify Required Fields for New User

| Field | Details |
|---|---|
| Requirement ID | REQ-4.3 |
| Scenario ID | TS-ADMIN-006 |
| Priority | High |
| Test Type | Validation |
| Preconditions | User is logged in as Admin and Add User page is open |
| Test Data | Blank required fields |
| Screenshot Required | Yes |

### Test Steps

1. Open Admin module.
2. Click Add.
3. Leave required fields blank.
4. Click Save.
5. Observe validation messages.

### Expected Result

Required field messages appear and the incomplete user record is not saved.

### Actual Result

_To be completed during execution._

### Status

_Not Run_

---

## TC-ADMIN-004: Search System Users

| Field | Details |
|---|---|
| Requirement ID | REQ-4.1 |
| Scenario ID | TS-ADMIN-003 |
| Priority | Medium |
| Test Type | Functional |
| Preconditions | User is logged in as Admin |
| Test Data | Existing username; a username that does not exist |
| Screenshot Required | Yes |
| Automated | `tests/test_admin_users.py::test_search_system_users_by_username`, `::test_search_with_no_match_shows_no_records` |

### Test Steps

1. Open Admin > Users.
2. Enter a username and click Search.
3. Repeat with a username that does not exist.

### Expected Result

The matching user is listed; an unknown username shows No Records Found.

### Actual Result

_To be completed during execution._

### Status

_Pass_ (2026-12-15, local OrangeHRM 5.9.1)

---

## TC-ADMIN-006: Create System User

| Field | Details |
|---|---|
| Requirement ID | REQ-4.2 |
| Scenario ID | TS-ADMIN-005 |
| Priority | High |
| Test Type | Functional |
| Preconditions | User is logged in as Admin; local instance only |
| Test Data | Role ESS, existing employee, Enabled, new username and valid password |
| Screenshot Required | Yes |
| Automated | `tests/test_admin_users.py::test_create_system_user_then_find_it` (local only; deletes the user afterwards) |

### Test Steps

1. Open Admin > Users and click Add.
2. Choose role, employee, status, username and matching passwords.
3. Click Save.
4. Search for the new username.

### Expected Result

The user is saved and appears in the list.

### Actual Result

_To be completed during execution._

### Status

_Pass_ (2026-12-15, local OrangeHRM 5.9.1)

---

## TC-ADMIN-007: Password Mismatch Validation

| Field | Details |
|---|---|
| Requirement ID | REQ-4.3 |
| Scenario ID | TS-ADMIN-007 |
| Priority | High |
| Test Type | Validation |
| Preconditions | User is logged in as Admin and Add User page is open |
| Test Data | Password and Confirm Password that differ |
| Screenshot Required | Yes |
| Automated | `tests/test_admin_users.py::test_add_user_password_mismatch_is_rejected` |

### Test Steps

1. Enter a password.
2. Enter a different value in Confirm Password.
3. Click Save.

### Expected Result

Passwords do not match is shown and the user is not created.

### Actual Result

_To be completed during execution._

### Status

_Pass_ (2026-12-15, local OrangeHRM 5.9.1)

---

## TC-REC-003: Search and Reset Candidates

| Field | Details |
|---|---|
| Requirement ID | REQ-6.1 |
| Scenario ID | TS-REC-003 |
| Priority | Medium |
| Test Type | Functional |
| Preconditions | User is logged in as Admin |
| Test Data | Candidate name that matches nobody |
| Screenshot Required | Yes |
| Automated | `tests/test_recruitment.py::test_candidate_search_with_no_match_then_reset` |

### Test Steps

1. Open Recruitment > Candidates.
2. Enter an unknown candidate name and click Search.
3. Click Reset.

### Expected Result

No Records Found is shown; Reset clears the filter.

### Actual Result

_To be completed during execution._

### Status

_Pass_ (2026-12-15, local OrangeHRM 5.9.1)

---

## TC-REC-004: Save Candidate Record

| Field | Details |
|---|---|
| Requirement ID | REQ-6.2 |
| Scenario ID | TS-REC-005 |
| Priority | Medium |
| Test Type | Functional |
| Preconditions | User is logged in as Admin; local instance only |
| Test Data | First name, unique last name, valid email |
| Screenshot Required | Yes |
| Automated | `tests/test_recruitment.py::test_add_candidate_saves_the_record` (local only; deletes the candidate) |

### Test Steps

1. Open Add Candidate.
2. Fill first name, last name and email.
3. Click Save.
4. Search the list for the last name.

### Expected Result

A success message appears and the candidate is listed.

### Actual Result

_To be completed during execution._

### Status

_Pass_ (2026-12-15, local OrangeHRM 5.9.1)

---

## TC-VAL-002: Invalid Date Validation

| Field | Details |
|---|---|
| Requirement ID | REQ-8.2 |
| Scenario ID | TS-VAL-003 |
| Priority | Medium |
| Test Type | Validation |
| Preconditions | User is logged in as Admin |
| Test Data | not-a-date |
| Screenshot Required | Yes |
| Automated | `tests/test_recruitment.py::test_invalid_filter_date_is_rejected` |

### Test Steps

1. Open Recruitment > Candidates.
2. Type not-a-date into a date filter and leave the field.

### Expected Result

A valid-date (yyyy-mm-dd) error is shown.

### Actual Result

_To be completed during execution._

### Status

_Pass_ (2026-12-15, local OrangeHRM 5.9.1)

---

## TC-VAL-003: Invalid Email Validation

| Field | Details |
|---|---|
| Requirement ID | REQ-8.2 |
| Scenario ID | TS-VAL-004 |
| Priority | Medium |
| Test Type | Validation |
| Preconditions | User is logged in as Admin |
| Test Data | not-an-email |
| Screenshot Required | Yes |
| Automated | `tests/test_recruitment.py::test_add_candidate_invalid_email_is_rejected` |

### Test Steps

1. Open Add Candidate.
2. Enter an invalid email.
3. Click Save.

### Expected Result

The expected-format error is shown and nothing is saved.

### Actual Result

_To be completed during execution._

### Status

_Pass_ (2026-12-15, local OrangeHRM 5.9.1)

---

## TC-UI-003: Cancel Button

| Field | Details |
|---|---|
| Requirement ID | REQ-9.2 |
| Scenario ID | TS-UI-005 |
| Priority | Medium |
| Test Type | Functional |
| Preconditions | User is logged in as Admin |
| Test Data | Partly filled Add Candidate form |
| Screenshot Required | Yes |
| Automated | `tests/test_recruitment.py::test_cancel_add_candidate_returns_to_list_without_saving` |

### Test Steps

1. Open Add Candidate.
2. Fill some fields.
3. Click Cancel.

### Expected Result

The candidate list opens and nothing is saved.

### Actual Result

_To be completed during execution._

### Status

_Pass_ (2026-12-15, local OrangeHRM 5.9.1)

---

## TC-MYINFO-003: Saved Personal Information Persists

| Field | Details |
|---|---|
| Requirement ID | REQ-7.2 |
| Scenario ID | TS-MYINFO-004 |
| Priority | Medium |
| Test Type | Functional |
| Preconditions | User is logged in as Admin; local instance only |
| Test Data | A new middle name (original restored afterwards) |
| Screenshot Required | Yes |
| Automated | `tests/test_personal_details.py::test_my_info_update_persists_after_reload` |

### Test Steps

1. Open My Info.
2. Change the middle name and click Save.
3. Reload the page.

### Expected Result

A success message appears and the new value is still shown after reload. This also covers the Save button (TC-UI-002).

### Actual Result

_To be completed during execution._

### Status

_Pass_ (2026-12-15, local OrangeHRM 5.9.1)

---

## TC-UI-002: Save Button

| Field | Details |
|---|---|
| Requirement ID | REQ-9.2 |
| Scenario ID | TS-UI-004 |
| Priority | Medium |
| Test Type | Functional |
| Preconditions | User is logged in as Admin; local instance only |
| Test Data | Same as TC-MYINFO-003 |
| Screenshot Required | Yes |
| Automated | `tests/test_personal_details.py::test_my_info_update_persists_after_reload` |

### Test Steps

1. Edit a field on My Info.
2. Click Save.

### Expected Result

The change is saved and confirmed.

### Actual Result

_To be completed during execution._

### Status

_Pass_ (2026-12-15, local OrangeHRM 5.9.1)

---

## TC-PIM-007: Save Employee Updates

| Field | Details |
|---|---|
| Requirement ID | REQ-3.4 |
| Scenario ID | TS-PIM-010 |
| Priority | Medium |
| Test Type | Functional |
| Preconditions | User is logged in as Admin; local instance only |
| Test Data | Throwaway employee created through the API |
| Screenshot Required | Yes |
| Automated | `tests/test_personal_details.py::test_pim_edit_employee_saves_changes` |

### Test Steps

1. Open the employee's Personal Details.
2. Change the middle name and click Save.
3. Reload the page.

### Expected Result

A success message appears and the change persists.

### Actual Result

_To be completed during execution._

### Status

_Pass_ (2026-12-15, local OrangeHRM 5.9.1)

---

# Epic 5: Leave Management

## TC-LEAVE-001: Verify Leave Module Opens

| Field | Details |
|---|---|
| Requirement ID | REQ-5.1 |
| Scenario ID | TS-LEAVE-001 |
| Priority | High |
| Test Type | Navigation |
| Preconditions | User is logged in |
| Test Data | Admin / admin123 |
| Screenshot Required | Yes |

### Test Steps

1. Log in using valid credentials.
2. Click Leave in the left navigation menu.
3. Observe the Leave page.

### Expected Result

The Leave module opens and displays leave-related page content.

### Actual Result

_To be completed during execution._

### Status

_Not Run_

---

## TC-LEAVE-002: Verify Required Leave Fields

| Field | Details |
|---|---|
| Requirement ID | REQ-5.3 |
| Scenario ID | TS-LEAVE-005 / TS-LEAVE-006 |
| Priority | High |
| Test Type | Validation |
| Preconditions | User is logged in and Apply Leave page is open |
| Test Data | Missing leave type and/or date |
| Screenshot Required | Yes |

### Test Steps

1. Open Leave module.
2. Open Apply Leave page if available.
3. Leave required leave fields blank.
4. Attempt to submit the request.
5. Observe validation messages.

### Expected Result

The system displays validation messages and does not submit an incomplete leave request.

### Actual Result

_To be completed during execution._

### Status

_Not Run_

---

## TC-LEAVE-004: Submit a Leave Request

| Field | Details |
|---|---|
| Requirement ID | REQ-5.2 |
| Scenario ID | TS-LEAVE-004 |
| Priority | High |
| Test Type | End-to-end |
| Preconditions | Local OrangeHRM with seed data; `seed.ess4` reports to `seed.supervisor` and has Annual Leave entitlement |
| Test Data | Annual Leave, one free weekday at least three weeks ahead, unique comment |
| Screenshot Required | Yes |
| Automated In | `tests/test_leave_workflow.py` |

### Test Steps

1. Sign in as the employee.
2. Open Leave > Apply.
3. Select Annual Leave, the date and a comment.
4. Click Apply.
5. Open My Leave and filter by the date.

### Expected Result

A success message is shown and the request is listed as Pending Approval.

### Actual Result

Matched the expected result on the local seeded instance (2026-12-15).

### Status

_Pass_

---

## TC-LEAVE-005: Supervisor Approves a Leave Request

| Field | Details |
|---|---|
| Requirement ID | REQ-5.4 |
| Scenario ID | TS-LEAVE-007 |
| Priority | High |
| Test Type | End-to-end |
| Preconditions | Local OrangeHRM with seed data; `seed.ess4` reports to `seed.supervisor` and has Annual Leave entitlement; TC-LEAVE-004 has been completed |
| Test Data | The pending request from TC-LEAVE-004 |
| Screenshot Required | Yes |
| Automated In | `tests/test_leave_workflow.py` |

### Test Steps

1. Sign in as the supervisor in a separate session.
2. Open Leave > Leave List and filter by the date.
3. Confirm the request shows the employee's name and click Approve.
4. Search again.
5. As the employee, open My Leave and filter by the date.

### Expected Result

The request leaves the supervisor's pending queue and the employee sees it as Scheduled. The test cancels the request afterwards, which restores the leave balance.

### Actual Result

Matched the expected result on the local seeded instance (2026-12-15).

### Status

_Pass_

---

# Epic 6: Recruitment Module

## TC-REC-001: Verify Recruitment Module Opens

| Field | Details |
|---|---|
| Requirement ID | REQ-6.1 |
| Scenario ID | TS-REC-001 |
| Priority | Medium |
| Test Type | Navigation |
| Preconditions | User is logged in |
| Test Data | Admin / admin123 |
| Screenshot Required | Yes |

### Test Steps

1. Log in using valid credentials.
2. Click Recruitment in the left navigation menu.
3. Observe the Recruitment page.

### Expected Result

The Recruitment module opens and displays candidate-related content.

### Actual Result

_To be completed during execution._

### Status

_Not Run_

---

## TC-REC-002: Verify Add Candidate Page Opens

| Field | Details |
|---|---|
| Requirement ID | REQ-6.2 |
| Scenario ID | TS-REC-004 |
| Priority | Medium |
| Test Type | Functional |
| Preconditions | User is logged in and Recruitment module is open |
| Test Data | None |
| Screenshot Required | Yes |

### Test Steps

1. Open Recruitment module.
2. Click Add if available.
3. Observe the Add Candidate form.

### Expected Result

The Add Candidate page opens and required candidate fields are visible.

### Actual Result

_To be completed during execution._

### Status

_Not Run_

---

# Epic 7: My Info Module

## TC-MYINFO-001: Verify My Info Module Opens

| Field | Details |
|---|---|
| Requirement ID | REQ-7.1 |
| Scenario ID | TS-MYINFO-001 |
| Priority | Medium |
| Test Type | Navigation |
| Preconditions | User is logged in |
| Test Data | Admin / admin123 |
| Screenshot Required | Yes |

### Test Steps

1. Log in using valid credentials.
2. Click My Info in the left navigation menu.
3. Observe the My Info page.

### Expected Result

The My Info module opens and displays personal information in a readable format.

### Actual Result

_To be completed during execution._

### Status

_Not Run_

---

# Epic 8: Validation and Error Handling

## TC-VAL-001: Verify Required Field Validation

| Field | Details |
|---|---|
| Requirement ID | REQ-8.1 |
| Scenario ID | TS-VAL-001 |
| Priority | High |
| Test Type | Validation |
| Preconditions | User is on a form with required fields |
| Test Data | Required fields left blank |
| Screenshot Required | Yes |

### Test Steps

1. Open a form with required fields.
2. Leave required fields blank.
3. Click Save or Submit.
4. Observe validation messages.

### Expected Result

Validation messages appear near the related fields and the form is not saved.

### Actual Result

_To be completed during execution._

### Status

_Not Run_

---

# Epic 9: User Interface and Usability

## TC-UI-001: Verify Page Layout Consistency

| Field | Details |
|---|---|
| Requirement ID | REQ-9.1 |
| Scenario ID | TS-UI-001 |
| Priority | Low |
| Test Type | UI |
| Preconditions | User is logged in |
| Test Data | None |
| Screenshot Required | Yes |

### Test Steps

1. Navigate to Dashboard, Admin, PIM, Leave, Recruitment, and My Info.
2. Observe layout, text, buttons, and navigation.
3. Capture screenshots of each page.

### Expected Result

Pages display consistent navigation, readable text, and no broken layout.

### Actual Result

_To be completed during execution._

### Status

_Not Run_

---

# Epic 10: Logout and Session Handling

## TC-LOGOUT-001: Verify User Logout

| Field | Details |
|---|---|
| Requirement ID | REQ-10.1 |
| Scenario ID | TS-LOGOUT-001 |
| Priority | High |
| Test Type | Functional |
| Preconditions | User is logged in |
| Test Data | Admin / admin123 |
| Screenshot Required | Yes |

### Test Steps

1. Log in using valid credentials.
2. Open the user dropdown menu.
3. Click Logout.
4. Observe the resulting page.

### Expected Result

The system logs the user out and redirects to the login page.

### Actual Result

_To be completed during execution._

### Status

_Not Run_

---

## TC-LOGOUT-002: Verify Restricted Access After Logout

| Field | Details |
|---|---|
| Requirement ID | REQ-10.2 |
| Scenario ID | TS-LOGOUT-003 |
| Priority | High |
| Test Type | Security/Session |
| Preconditions | User has logged out |
| Test Data | Protected dashboard URL |
| Screenshot Required | Yes |

### Test Steps

1. Log in using valid credentials.
2. Navigate to Dashboard.
3. Log out.
4. Attempt to access a protected page using browser back button or direct URL.
5. Observe system behavior.

### Expected Result

The system requires login again and does not expose protected user data.

### Actual Result

_To be completed during execution._

### Status

_Not Run_

---

# Execution Notes

- Capture screenshots for each test marked "Screenshot Required."
- Save screenshots under `evidence/screenshots/`.
- Log any failed expected result as a defect.
- Link defects to Requirement ID and Test Case ID.
- Update status as Pass, Fail, Blocked, or Not Run.

---

# Epic 11: REST API

API test cases are automated only (`pytest -m api`, no browser) and live in `tests/api/`. Steps and expected results are in each test's docstring and assertions. **Runs against:** `Any` = read-only, safe on the public demo; `Local` = creates/changes data, skipped unless `BASE_URL` is a local instance; `Local + seed` = also needs the accounts from `scripts/seed_local_data.py`.

| Test Case ID | Requirement ID | Scenario ID | Title | Test Type | Runs against | Automated test (`tests/api/`) |
|---|---|---|---|---|---|---|
| TC-API-001 | REQ-11.1 | TS-API-001 | Anonymous request is rejected with 401 (5 endpoints) | Security | Any | `test_api_auth.py::test_anonymous_request_is_rejected` |
| TC-API-002 | REQ-11.1 | TS-API-001 | Invalid credentials do not create a session | Negative | Any | `test_api_auth.py::test_invalid_credentials_do_not_create_a_session` |
| TC-API-003 | REQ-11.1 | TS-API-001 | Valid admin session can read | Functional | Any | `test_api_auth.py::test_valid_admin_session_can_read` |
| TC-API-004 | REQ-11.2 | TS-API-002 | List endpoints follow the response envelope (6 endpoints) | Functional | Any | `test_api_contract.py::test_list_endpoint_follows_the_response_envelope` |
| TC-API-005 | REQ-11.2 | TS-API-002 | Employee records expose the documented fields | Functional | Any | `test_api_contract.py::test_employee_records_expose_the_documented_fields` |
| TC-API-006 | REQ-11.2 | TS-API-002 | Pagination pages do not overlap and total is stable | Functional | Any | `test_api_contract.py::test_pagination_pages_do_not_overlap_and_total_is_stable` |
| TC-API-007 | REQ-11.2 | TS-API-002 | Employee count matches list total | Functional | Any | `test_api_contract.py::test_employee_count_matches_list_total` |
| TC-API-008 | REQ-11.2 | TS-API-002 | Name filter returns only matching employees | Functional | Any | `test_api_contract.py::test_name_filter_returns_only_matching_employees` |
| TC-API-009 | REQ-11.3 | TS-API-003 | Invalid query parameters rejected with the offending key (3 cases) | Validation | Any | `test_api_validation.py::test_invalid_query_parameters_are_rejected_with_the_offending_key` |
| TC-API-010 | REQ-11.3 | TS-API-003 | Unknown route returns 404 | Negative | Any | `test_api_validation.py::test_unknown_route_returns_404` |
| TC-API-011 | REQ-11.3 | TS-API-003 | Invalid employee body rejected and creates nothing (5 cases) | Validation | Local | `test_api_validation.py::test_invalid_employee_body_is_rejected_and_creates_nothing` |
| TC-API-012 | REQ-11.3 | TS-API-003 | Weak password rejected when creating a user | Security | Local | `test_api_validation.py::test_weak_password_is_rejected_when_creating_a_user` |
| TC-API-013 | REQ-11.4 | TS-API-004 | Employee lifecycle: create, read, update, duplicate id, delete | Functional | Local | `test_api_crud.py::test_employee_full_lifecycle` |
| TC-API-014 | REQ-11.4 | TS-API-004 | Deleting a nonexistent employee returns 404 | Negative | Local | `test_api_crud.py::test_deleting_a_nonexistent_employee_is_a_404` |
| TC-API-015 | REQ-11.4 | TS-API-004 | Job title lifecycle and uniqueness | Functional | Local | `test_api_crud.py::test_job_title_lifecycle_and_uniqueness` |
| TC-API-016 | REQ-11.5 | TS-API-005 | Role access matrix: each role gets 200 or 403 as its definition implies | Security | Local + seed | `test_api_roles.py::test_role_access_matrix` |
| TC-API-017 | REQ-11.5 | TS-API-005 | ESS user cannot see other employees | Security | Local + seed | `test_api_roles.py::test_ess_user_cannot_see_other_employees` |
| TC-API-018 | REQ-11.5 | TS-API-005 | Supervisor sees only their team | Security | Local + seed | `test_api_roles.py::test_supervisor_sees_only_their_team` |
| TC-API-019 | REQ-11.5 | TS-API-005 | Interviewer sees only their candidate | Security | Local + seed | `test_api_roles.py::test_interviewer_sees_only_the_candidate_they_interview` |
| TC-API-020 | REQ-11.5 | TS-API-005 | Hiring manager sees their vacancy | Functional | Local + seed | `test_api_roles.py::test_hiring_manager_sees_their_vacancy` |
| TC-API-021 | REQ-11.5 | TS-API-005 | Project admin sees administered projects | Functional | Local + seed | `test_api_roles.py::test_project_admin_sees_the_projects_they_administer` |
| TC-API-022 | REQ-11.5 | TS-API-005 | Reviewer sees the assigned review | Functional | Local + seed | `test_api_roles.py::test_reviewer_sees_the_review_assigned_to_them` |
| TC-API-023 | REQ-11.5 | TS-API-005 | Disabled user cannot log in | Security | Local + seed | `test_api_roles.py::test_disabled_user_cannot_log_in` |
| TC-API-024 | REQ-11.3 | TS-API-003 | Malformed JSON body gets 400 and changes nothing (xfail, BUG-ORANGEHRM-002) | Negative | Local | `test_api_validation.py::test_malformed_json_body_is_rejected_and_changes_nothing` |
| TC-API-025 | REQ-11.3 | TS-API-003 | Nonexistent employee returns 404 (xfail, BUG-ORANGEHRM-001) | Negative | Any | `test_api_validation.py::test_nonexistent_employee_returns_404` |
