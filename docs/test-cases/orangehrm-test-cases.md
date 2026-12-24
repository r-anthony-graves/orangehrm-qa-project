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
| Runs against | Any |
| Automated by | `tests/test_login.py::test_valid_login` |

### Test Steps

1. Open OrangeHRM.
2. Enter valid username `Admin`.
3. Enter valid password `admin123`.
4. Click the Login button.
5. Observe the resulting page.

### Expected Result

The system logs in successfully and displays the Dashboard page.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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
| Runs against | Any |
| Automated by | `tests/test_login.py::test_invalid_login` |

### Test Steps

1. Open OrangeHRM.
2. Enter invalid username.
3. Enter invalid password.
4. Click the Login button.
5. Observe the validation message.

### Expected Result

The system displays an invalid credentials message and keeps the user on the login page.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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
| Runs against | Local + seed |
| Automated by | `tests/site/test_sign_in_and_dashboard.py::test_one_blank_sign_in_field` |

### Test Steps

1. Open OrangeHRM.
2. Leave the username field blank.
3. Enter a password.
4. Click the Login button.

### Expected Result

The system displays a required field message for the username field and does not log in.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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
| Runs against | Local + seed |
| Automated by | `tests/site/test_sign_in_and_dashboard.py::test_one_blank_sign_in_field` |

### Test Steps

1. Open OrangeHRM.
2. Enter a valid username.
3. Leave the password field blank.
4. Click the Login button.

### Expected Result

The system displays a required field message for the password field and does not log in.

### Actual Result

The password field shows "Required" and the user stays on the sign-in page.

### Status

Pass (December 16, 2026)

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
| Runs against | Local + seed |
| Automated by | `tests/test_dashboard.py::test_dashboard_loads_after_login`, `tests/site/test_sign_in_and_dashboard.py::test_dashboard_widgets_are_shown`, `tests/test_requirement_screenshots.py::test_navigation_menu_requirement_screenshot` |

### Test Steps

1. Log in using valid credentials.
2. Wait for the Dashboard page to load.
3. Verify the Dashboard heading is visible.
4. Verify dashboard widgets or sections are visible.
5. Verify the side navigation menu is visible.

### Expected Result

Dashboard page loads successfully with visible dashboard content and navigation menu.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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
| Runs against | Any |
| Automated by | `tests/test_requirement_screenshots.py::test_navigation_menu_requirement_screenshot` |

### Test Steps

1. Log in using valid credentials.
2. Locate the left navigation menu.
3. Verify Admin, PIM, Leave, Time, Recruitment, and My Info menu items are visible.
4. Click each selected menu item one at a time.
5. Confirm each selected page loads.

### Expected Result

Each selected module page loads correctly and does not display a blank or broken page.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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
| Runs against | Any |
| Automated by | `tests/test_navigation.py::test_pim_navigation` |

### Test Steps

1. Log in using valid credentials.
2. Click the PIM menu item.
3. Observe the page title and page content.

### Expected Result

The PIM module opens successfully and PIM-related page content is visible.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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
| Runs against | Local + seed |
| Automated by | `tests/site/test_pim.py::test_add_employee_through_the_form` |

### Test Steps

1. Log in using valid credentials.
2. Open the PIM module.
3. Open the Add Employee page.
4. Observe the Add Employee form.

### Expected Result

The Add Employee page opens and displays employee name fields and Save button.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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
| Runs against | Local + seed |
| Automated by | `tests/site/test_pim.py::test_add_employee_through_the_form` |

### Test Steps

1. Open Add Employee page.
2. Enter first name.
3. Enter last name.
4. Click Save.
5. Observe confirmation or employee profile page.

### Expected Result

The employee record is saved or the system opens the employee profile page after saving.

### Actual Result

The employee's profile opens, and the employee is in the employee list.

### Status

Pass (December 16, 2026)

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
| Runs against | Local + seed |
| Automated by | `tests/site/test_pim.py::test_add_employee_required_names` |

### Test Steps

1. Open Add Employee page.
2. Leave required employee name fields blank.
3. Click Save.
4. Observe field validation messages.

### Expected Result

The system displays validation messages and does not save the employee record.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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
| Runs against | Local + seed |
| Automated by | `tests/site/test_pim.py::test_employee_search_returns_only_matches`, `tests/site/test_pim.py::test_employee_search_with_no_match` |

### Test Steps

1. Open PIM module.
2. Open Employee List.
3. Enter employee name or employee ID.
4. Click Search.
5. Observe search results.

### Expected Result

Matching employee records are displayed. If no match exists, a clear no-records message appears.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

---

## TC-PIM-006: Open an Employee's Profile

| Field | Details |
|---|---|
| Requirement ID | REQ-3.4 |
| Scenario ID | TS-PIM-009 |
| Priority | Medium |
| Test Type | Functional |
| Preconditions | User is logged in as Admin; an employee exists |
| Test Data | A temporary employee |
| Screenshot Required | Yes |
| Runs against | Local |
| Automated by | `tests/test_personal_details.py::test_pim_edit_employee_saves_changes` |

### Test Steps

1. Open the employee's profile.
2. Wait for the Personal Details form to load.

### Expected Result

The profile opens with the employee's details ready to edit.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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
| Runs against | Any |
| Automated by | `tests/test_navigation.py::test_admin_navigation` |

### Test Steps

1. Log in as Admin.
2. Click Admin in the left navigation menu.
3. Observe the Admin page.

### Expected Result

The Admin module opens and displays system user management content.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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
| Runs against | Any |
| Automated by | `tests/test_requirement_screenshots.py::test_admin_requirement_screenshots` |

### Test Steps

1. Open Admin module.
2. Observe system users area.
3. Verify user details such as username, role, employee name, and status appear where available.

### Expected Result

The system users list or search results area displays correctly.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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
| Runs against | Local + seed |
| Automated by | `tests/test_requirement_screenshots.py::test_admin_requirement_screenshots`, `tests/site/test_admin_settings.py::test_settings_required_fields` |

### Test Steps

1. Open Admin module.
2. Click Add.
3. Leave required fields blank.
4. Click Save.
5. Observe validation messages.

### Expected Result

Required field messages appear and the incomplete user record is not saved.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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
| Runs against | Any |
| Automated by | `tests/test_admin_users.py::test_search_system_users_by_username`, `tests/test_admin_users.py::test_search_with_no_match_shows_no_records` |

### Test Steps

1. Open Admin > Users.
2. Enter a username and click Search.
3. Repeat with a username that does not exist.

### Expected Result

The matching user is listed; an unknown username shows No Records Found.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

---

## TC-ADMIN-005: Open the Add User Page

| Field | Details |
|---|---|
| Requirement ID | REQ-4.2 |
| Scenario ID | TS-ADMIN-004 |
| Priority | High |
| Test Type | Functional |
| Preconditions | User is logged in as Admin |
| Test Data | None |
| Screenshot Required | Yes |
| Runs against | Any |
| Automated by | `tests/test_requirement_screenshots.py::test_admin_requirement_screenshots` |

### Test Steps

1. Open the Admin module.
2. Click Add.
3. Observe the page heading.

### Expected Result

The Add User page opens.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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
| Runs against | Local |
| Automated by | `tests/test_admin_users.py::test_create_system_user_then_find_it` |

### Test Steps

1. Open Admin > Users and click Add.
2. Choose role, employee, status, username and matching passwords.
3. Click Save.
4. Search for the new username.

### Expected Result

The user is saved and appears in the list.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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
| Runs against | Any |
| Automated by | `tests/test_admin_users.py::test_add_user_password_mismatch_is_rejected` |

### Test Steps

1. Enter a password.
2. Enter a different value in Confirm Password.
3. Click Save.

### Expected Result

Passwords do not match is shown and the user is not created.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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
| Runs against | Any |
| Automated by | `tests/test_recruitment.py::test_candidate_search_with_no_match_then_reset` |

### Test Steps

1. Open Recruitment > Candidates.
2. Enter an unknown candidate name and click Search.
3. Click Reset.

### Expected Result

No Records Found is shown; Reset clears the filter.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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
| Runs against | Local |
| Automated by | `tests/test_recruitment.py::test_add_candidate_saves_the_record` |

### Test Steps

1. Open Add Candidate.
2. Fill first name, last name and email.
3. Click Save.
4. Search the list for the last name.

### Expected Result

A success message appears and the candidate is listed.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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
| Runs against | Any |
| Automated by | `tests/test_recruitment.py::test_invalid_filter_date_is_rejected` |

### Test Steps

1. Open Recruitment > Candidates.
2. Type not-a-date into a date filter and leave the field.

### Expected Result

An error asks for a valid date.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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
| Runs against | Any |
| Automated by | `tests/test_recruitment.py::test_add_candidate_invalid_email_is_rejected` |

### Test Steps

1. Open Add Candidate.
2. Enter an invalid email.
3. Click Save.

### Expected Result

The expected-format error is shown and the form stays open.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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
| Runs against | Any |
| Automated by | `tests/test_recruitment.py::test_cancel_add_candidate_returns_to_list_without_saving` |

### Test Steps

1. Open Add Candidate.
2. Fill some fields.
3. Click Cancel.

### Expected Result

The candidate list opens.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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
| Runs against | Local |
| Automated by | `tests/test_personal_details.py::test_my_info_update_persists_after_reload` |

### Test Steps

1. Open My Info.
2. Change the middle name and click Save.
3. Reload the page.

### Expected Result

A success message appears and the new value is still shown after reload. This also covers the Save button (TC-UI-002).

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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
| Runs against | Local |
| Automated by | `tests/test_personal_details.py::test_my_info_update_persists_after_reload` |

### Test Steps

1. Edit a field on My Info.
2. Click Save.

### Expected Result

The change is saved and confirmed.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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
| Runs against | Local |
| Automated by | `tests/test_personal_details.py::test_pim_edit_employee_saves_changes` |

### Test Steps

1. Open the employee's Personal Details.
2. Change the middle name and click Save.
3. Reload the page.

### Expected Result

A success message appears and the change persists.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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
| Runs against | Local + seed |
| Automated by | `tests/test_requirement_screenshots.py::test_leave_requirement_screenshots`, `tests/site/test_sign_in_and_dashboard.py::test_leave_options_are_shown` |

### Test Steps

1. Log in using valid credentials.
2. Click Leave in the left navigation menu.
3. Observe the Leave page.

### Expected Result

The Leave module opens and displays leave-related page content.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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
| Runs against | Local + seed |
| Automated by | `tests/site/test_leave.py::test_apply_leave_required_fields` |

### Test Steps

1. Open Leave module.
2. Open Apply Leave page if available.
3. Leave required leave fields blank.
4. Attempt to submit the request.
5. Observe validation messages.

### Expected Result

The system displays validation messages and does not submit an incomplete leave request.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

---

## TC-LEAVE-003: Open the Apply Leave Page

| Field | Details |
|---|---|
| Requirement ID | REQ-5.2 |
| Scenario ID | TS-LEAVE-003 |
| Priority | Medium |
| Test Type | Functional |
| Preconditions | User is logged in |
| Test Data | None |
| Screenshot Required | Yes |
| Runs against | Any |
| Automated by | `tests/test_requirement_screenshots.py::test_leave_requirement_screenshots` |

### Test Steps

1. Open the Leave module.
2. Open the Apply Leave page.
3. Observe the page heading and the Leave Type field.

### Expected Result

The Apply Leave page opens and shows the Leave Type field.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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
| Runs against | Local + seed |
| Automated by | `tests/test_leave_workflow.py::test_supervisor_approves_employee_leave_request` |

### Test Steps

1. Sign in as the employee.
2. Open Leave > Apply.
3. Select Annual Leave, the date and a comment.
4. Click Apply.
5. Open My Leave and filter by the date.

### Expected Result

A success message is shown and the request is listed as Pending Approval.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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
| Runs against | Local + seed |
| Automated by | `tests/test_leave_workflow.py::test_supervisor_approves_employee_leave_request` |

### Test Steps

1. Sign in as the supervisor in a separate session.
2. Open Leave > Leave List and filter by the date.
3. Confirm the request shows the employee's name and click Approve.
4. Search again.
5. As the employee, open My Leave and filter by the date.

### Expected Result

The request leaves the supervisor's pending queue and the employee sees it as Scheduled. The test cancels the request afterwards, which restores the leave balance.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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
| Runs against | Any |
| Automated by | `tests/test_requirement_screenshots.py::test_recruitment_requirement_screenshots` |

### Test Steps

1. Log in using valid credentials.
2. Click Recruitment in the left navigation menu.
3. Observe the Recruitment page.

### Expected Result

The Recruitment module opens and displays candidate-related content.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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
| Runs against | Local |
| Automated by | `tests/test_recruitment.py::test_add_candidate_saves_the_record` |

### Test Steps

1. Open Recruitment module.
2. Click Add if available.
3. Observe the Add Candidate form.

### Expected Result

The Add Candidate page opens and required candidate fields are visible.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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
| Runs against | Any |
| Automated by | `tests/test_requirement_screenshots.py::test_my_info_requirement_screenshots` |

### Test Steps

1. Log in using valid credentials.
2. Click My Info in the left navigation menu.
3. Observe the My Info page.

### Expected Result

The My Info module opens and displays personal information in a readable format.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

---

## TC-MYINFO-002: Edit Personal Information

| Field | Details |
|---|---|
| Requirement ID | REQ-7.2 |
| Scenario ID | TS-MYINFO-003 |
| Priority | Medium |
| Test Type | Functional |
| Preconditions | User is logged in |
| Test Data | A new middle name |
| Screenshot Required | Yes |
| Runs against | Local |
| Automated by | `tests/test_personal_details.py::test_my_info_update_persists_after_reload` |

### Test Steps

1. Open My Info.
2. Change the middle name.
3. Click Save.

### Expected Result

The field can be edited, and a message confirms the change was saved.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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
| Runs against | Local + seed |
| Automated by | `tests/test_requirement_screenshots.py::test_validation_and_usability_requirement_screenshots`, `tests/site/test_admin_settings.py::test_settings_required_fields` |

### Test Steps

1. Open a form with required fields.
2. Leave required fields blank.
3. Click Save or Submit.
4. Observe validation messages.

### Expected Result

Validation messages appear near the related fields and the form is not saved.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

---

## TC-VAL-004: Password Rules Are Enforced

| Field | Details |
|---|---|
| Requirement ID | REQ-8.2 |
| Scenario ID | TS-VAL-005 |
| Priority | Medium |
| Test Type | Validation |
| Preconditions | User is logged in as Admin |
| Test Data | Two different passwords |
| Screenshot Required | Yes |
| Runs against | Any |
| Automated by | `tests/test_requirement_screenshots.py::test_validation_and_usability_requirement_screenshots` |

### Test Steps

1. Open the Add User form.
2. Enter a password, and a different one to confirm it.
3. Click Save.

### Expected Result

The form says "Passwords do not match".

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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
| Runs against | Any |
| Automated by | None |

### Test Steps

1. Navigate to Dashboard, Admin, PIM, Leave, Recruitment, and My Info.
2. Observe layout, text, buttons, and navigation.
3. Capture screenshots of each page.

### Expected Result

Pages display consistent navigation, readable text, and no broken layout.

### Actual Result

The screenshots were taken, but nobody has reviewed the layout yet.

### Status

Not Verified (December 16, 2026)

---

## TC-UI-004: Reset Clears the Search

| Field | Details |
|---|---|
| Requirement ID | REQ-9.2 |
| Scenario ID | TS-UI-006 |
| Priority | Medium |
| Test Type | Functional |
| Preconditions | User is logged in as Admin |
| Test Data | A username that does not exist |
| Screenshot Required | Yes |
| Runs against | Any |
| Automated by | `tests/test_admin_users.py::test_reset_clears_the_user_search` |

### Test Steps

1. Open Admin > Users.
2. Search for a username that does not exist, so the list is empty.
3. Click Reset.

### Expected Result

The Username field is empty and users are listed again.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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
| Runs against | Any |
| Automated by | `tests/test_navigation.py::test_logout` |

### Test Steps

1. Log in using valid credentials.
2. Open the user dropdown menu.
3. Click Logout.
4. Observe the resulting page.

### Expected Result

The system logs the user out and redirects to the login page.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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
| Runs against | Any |
| Automated by | `tests/test_requirement_screenshots.py::test_logout_restricted_access_requirement_screenshot` |

### Test Steps

1. Log in using valid credentials.
2. Navigate to Dashboard.
3. Log out.
4. Attempt to access a protected page using browser back button or direct URL.
5. Observe system behavior.

### Expected Result

The system requires login again and does not expose protected user data.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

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

---

# Full-Site Browser Tests

These test cases are automated only (`python -m pytest -m site`) and live in `tests/site/`. The [test knowledge base](../knowledge-base/README.md) explains each one. All of them need a local OrangeHRM with the accounts from `scripts/seed_local_data.py`, and are skipped everywhere else.

| Test Case ID | Requirement ID | Scenario ID | Title | Test Type | Runs against | Automated test (`tests/site/`) |
|---|---|---|---|---|---|---|
| TC-SITE-001 | REQ-1.2 | TS-LOGIN-005 | The password is hidden while typing | Security | Local + seed | `test_sign_in_and_dashboard.py::test_password_is_masked` |
| TC-SITE-002 | REQ-1.3 | TS-LOGIN-004 | One blank sign-in field is pointed out (2 cases) | Negative | Local + seed | `test_sign_in_and_dashboard.py::test_one_blank_sign_in_field` |
| TC-SITE-003 | REQ-1.4 | TS-LOGIN-006 | The password reset page opens | Functional | Local + seed | `test_sign_in_and_dashboard.py::test_forgotten_password_page_opens` |
| TC-SITE-004 | REQ-1.4 | TS-LOGIN-006 | An employee changes their own password | Functional | Local + seed | `test_pim.py::test_employee_changes_their_password` |
| TC-SITE-005 | REQ-1.4 | TS-LOGIN-006 | Changing a password needs the current one | Security | Local + seed | `test_pim.py::test_change_password_needs_the_current_one` |
| TC-SITE-006 | REQ-2.1 | TS-DASH-002 | The dashboard shows its widgets | Functional | Local + seed | `test_sign_in_and_dashboard.py::test_dashboard_widgets_are_shown` |
| TC-SITE-007 | REQ-2.3 | TS-DASH-005 | Quick Launch shortcuts open the right screen (6 cases) | Functional | Local + seed | `test_sign_in_and_dashboard.py::test_quick_launch_shortcuts` |
| TC-SITE-008 | REQ-2.3 | TS-DASH-005 | Searching the menu filters the modules | Functional | Local + seed | `test_sign_in_and_dashboard.py::test_menu_search_filters_the_modules` |
| TC-SITE-009 | REQ-2.3 | TS-DASH-005 | About shows the installed version | Functional | Local + seed | `test_sign_in_and_dashboard.py::test_about_shows_the_version` |
| TC-SITE-010 | REQ-3.1 | TS-PIM-003 | A new employee can be added through the form | Functional | Local + seed | `test_pim.py::test_add_employee_through_the_form` |
| TC-SITE-011 | REQ-3.1 | TS-PIM-001 | An employee can be added together with a login | Functional | Local + seed | `test_pim.py::test_add_employee_with_login_details` |
| TC-SITE-012 | REQ-3.1 | TS-PIM-001 | Employees can be imported from a CSV file | Functional | Local + seed | `test_pim.py::test_employees_can_be_imported_from_csv` |
| TC-SITE-013 | REQ-3.1 | TS-PIM-001 | Import refuses files that aren't CSV | Negative | Local + seed | `test_pim.py::test_import_rejects_other_file_types` |
| TC-SITE-014 | REQ-3.2 | TS-PIM-004 | First and last name are required | Negative | Local + seed | `test_pim.py::test_add_employee_required_names` |
| TC-SITE-015 | REQ-3.2 | TS-PIM-004 | Two employees can't share an ID | Negative | Local + seed | `test_pim.py::test_duplicate_employee_id_is_rejected` |
| TC-SITE-016 | REQ-3.3 | TS-PIM-006 | Employee search returns only matches (4 cases) | Functional | Local + seed | `test_pim.py::test_employee_search_returns_only_matches` |
| TC-SITE-017 | REQ-3.3 | TS-PIM-008 | A search with no match says so | Negative | Local + seed | `test_pim.py::test_employee_search_with_no_match` |
| TC-SITE-018 | REQ-3.5 | TS-PIM-011 | Profile records can be added, edited and deleted (10 cases) | Functional | Local + seed | `test_employee_profile.py::test_profile_record_can_be_added_edited_and_deleted` |
| TC-SITE-019 | REQ-3.5 | TS-PIM-011 | Education records can be deleted | Functional | Local + seed | `test_employee_profile.py::test_education_can_be_deleted` |
| TC-SITE-020 | REQ-3.5 | TS-PIM-011 | A membership without an amount can be edited | Functional | Local + seed | `test_employee_profile.py::test_membership_without_an_amount_can_be_edited` |
| TC-SITE-021 | REQ-3.5 | TS-PIM-011 | Profile sections enforce their required fields (11 cases) | Negative | Local + seed | `test_employee_profile.py::test_profile_record_required_fields` |
| TC-SITE-022 | REQ-3.5 | TS-PIM-011 | Contact details are kept | Functional | Local + seed | `test_employee_profile.py::test_contact_details_are_saved` |
| TC-SITE-023 | REQ-3.5 | TS-PIM-011 | Badly formed contact details are refused | Negative | Local + seed | `test_employee_profile.py::test_contact_details_reject_bad_values` |
| TC-SITE-024 | REQ-3.5 | TS-PIM-011 | Job details are kept | Functional | Local + seed | `test_employee_profile.py::test_job_details_are_saved` |
| TC-SITE-025 | REQ-3.5 | TS-PIM-011 | A supervisor can be assigned and removed | Functional | Local + seed | `test_employee_profile.py::test_supervisor_can_be_assigned_and_removed` |
| TC-SITE-026 | REQ-3.5 | TS-PIM-011 | Attachments survive upload and download | Functional | Local + seed | `test_employee_profile.py::test_attachment_can_be_uploaded_downloaded_and_deleted` |
| TC-SITE-027 | REQ-3.5 | TS-PIM-011 | A profile picture can be changed | Functional | Local + seed | `test_employee_profile.py::test_profile_picture_can_be_changed` |
| TC-SITE-028 | REQ-3.5 | TS-PIM-011 | Only pictures are accepted as a profile picture | Security | Local + seed | `test_employee_profile.py::test_profile_picture_rejects_other_file_types` |
| TC-SITE-029 | REQ-3.6 | TS-PIM-012 | An employee can be deleted | Functional | Local + seed | `test_pim.py::test_employee_can_be_deleted_from_the_list` |
| TC-SITE-030 | REQ-3.6 | TS-PIM-012 | Several employees can be deleted at once | Functional | Local + seed | `test_pim.py::test_several_employees_can_be_deleted_at_once` |
| TC-SITE-031 | REQ-3.6 | TS-PIM-012 | Employment can be ended and resumed | Functional | Local + seed | `test_employee_profile.py::test_employee_can_be_terminated_and_reactivated` |
| TC-SITE-032 | REQ-3.7 | TS-PIM-013 | A custom report can be defined, run and deleted | Functional | Local + seed | `test_pim.py::test_employee_report_can_be_defined_run_and_deleted` |
| TC-SITE-033 | REQ-4.3 | TS-ADMIN-006 | Usernames must be unique | Negative | Local + seed | `test_admin_settings.py::test_duplicate_username_is_rejected` |
| TC-SITE-034 | REQ-4.3 | TS-ADMIN-006 | Weak passwords are refused (4 cases) | Security | Local + seed | `test_admin_settings.py::test_weak_password_is_rejected` |
| TC-SITE-035 | REQ-4.4 | TS-ADMIN-008 | A disabled user can't sign in | Security | Local + seed | `test_admin_settings.py::test_disabled_user_cannot_sign_in` |
| TC-SITE-036 | REQ-4.4 | TS-ADMIN-008 | A system user can be deleted | Functional | Local + seed | `test_admin_settings.py::test_user_can_be_deleted` |
| TC-SITE-037 | REQ-4.5 | TS-ADMIN-009 | Every shared list can be maintained (23 cases) | Functional | Local + seed | `test_records.py::test_record_can_be_added_edited_and_deleted` |
| TC-SITE-038 | REQ-4.5 | TS-ADMIN-009 | Cancelling a deletion keeps the item (23 cases) | Functional | Local + seed | `test_records.py::test_deleting_a_record_can_be_cancelled` |
| TC-SITE-039 | REQ-4.5 | TS-ADMIN-009 | Shared lists enforce their required fields (23 cases) | Negative | Local + seed | `test_records.py::test_record_required_fields` |
| TC-SITE-040 | REQ-4.5 | TS-ADMIN-009 | Names that are too long are refused (23 cases) | Boundary | Local + seed | `test_records.py::test_record_name_has_a_length_limit` |
| TC-SITE-041 | REQ-4.5 | TS-ADMIN-009 | Duplicate items are refused (22 cases) | Negative | Local + seed | `test_records.py::test_duplicate_record_is_rejected` |
| TC-SITE-042 | REQ-4.5 | TS-ADMIN-009 | A pay grade needs a sensible salary range | Boundary | Local + seed | `test_admin_settings.py::test_pay_grade_currency_range` |
| TC-SITE-043 | REQ-4.5 | TS-ADMIN-009 | Locations can be searched | Functional | Local + seed | `test_admin_settings.py::test_locations_can_be_searched` |
| TC-SITE-044 | REQ-4.6 | TS-ADMIN-010 | Organization units can be maintained | Functional | Local + seed | `test_admin_settings.py::test_organization_unit_can_be_added_edited_and_deleted` |
| TC-SITE-045 | REQ-4.6 | TS-ADMIN-010 | A unit with only a name can be edited | Functional | Local + seed | `test_admin_settings.py::test_organization_unit_with_only_a_name_can_be_edited` |
| TC-SITE-046 | REQ-4.6 | TS-ADMIN-010 | Organization details are kept | Functional | Local + seed | `test_admin_settings.py::test_organization_details_can_be_changed` |
| TC-SITE-047 | REQ-4.6 | TS-ADMIN-010 | Email subscribers can be added and deleted | Functional | Local + seed | `test_admin_settings.py::test_subscriber_can_be_added_and_deleted` |
| TC-SITE-048 | REQ-4.6 | TS-ADMIN-010 | Settings forms enforce their required fields (2 cases) | Negative | Local + seed | `test_admin_settings.py::test_settings_required_fields` |
| TC-SITE-049 | REQ-4.6 | TS-ADMIN-010 | A module can be switched off and on | Functional | Local + seed | `test_admin_settings.py::test_module_can_be_switched_off_and_on` |
| TC-SITE-050 | REQ-4.6 | TS-ADMIN-010 | Language settings can be saved | Functional | Local + seed | `test_admin_settings.py::test_language_settings_are_saved` |
| TC-SITE-051 | REQ-4.6 | TS-ADMIN-010 | Optional profile fields can be shown or hidden | Functional | Local + seed | `test_admin_settings.py::test_optional_employee_fields_can_be_switched_on` |
| TC-SITE-052 | REQ-4.6 | TS-ADMIN-010 | An invalid brand color is refused | Negative | Local + seed | `test_admin_settings.py::test_branding_rejects_an_invalid_color` |
| TC-SITE-053 | REQ-4.6 | TS-ADMIN-010 | LDAP settings enforce their required fields | Negative | Local + seed | `test_admin_settings.py::test_ldap_required_fields` |
| TC-SITE-054 | REQ-5.1 | TS-LEAVE-002 | The Leave menu shows its options | Functional | Local + seed | `test_sign_in_and_dashboard.py::test_leave_options_are_shown` |
| TC-SITE-055 | REQ-5.2 | TS-LEAVE-003 | The same day can't be requested twice | Negative | Local + seed | `test_leave.py::test_overlapping_leave_is_refused` |
| TC-SITE-056 | REQ-5.2 | TS-LEAVE-003 | The end date can't be before the start date | Boundary | Local + seed | `test_leave.py::test_apply_leave_rejects_dates_in_the_wrong_order` |
| TC-SITE-057 | REQ-5.2 | TS-LEAVE-003 | Without leave to take, nobody can apply | Negative | Local + seed | `test_leave.py::test_employee_without_entitlement_cannot_apply` |
| TC-SITE-058 | REQ-5.3 | TS-LEAVE-005 | Leave type and dates are required | Negative | Local + seed | `test_leave.py::test_apply_leave_required_fields` |
| TC-SITE-059 | REQ-5.5 | TS-LEAVE-009 | A supervisor rejects a leave request | Functional | Local + seed | `test_leave.py::test_supervisor_rejects_a_leave_request` |
| TC-SITE-060 | REQ-5.5 | TS-LEAVE-009 | An employee cancels their own request | Functional | Local + seed | `test_leave.py::test_employee_cancels_their_own_request` |
| TC-SITE-061 | REQ-5.5 | TS-LEAVE-009 | An administrator assigns leave | Functional | Local + seed | `test_leave.py::test_admin_assigns_leave` |
| TC-SITE-062 | REQ-5.6 | TS-LEAVE-010 | Entitlements can be maintained | Functional | Local + seed | `test_leave.py::test_entitlement_can_be_added_edited_and_deleted` |
| TC-SITE-063 | REQ-5.6 | TS-LEAVE-010 | Entitlements enforce their required fields | Negative | Local + seed | `test_leave.py::test_entitlement_required_fields` |
| TC-SITE-064 | REQ-5.6 | TS-LEAVE-010 | Leave reports show the entitlement | Functional | Local + seed | `test_leave.py::test_leave_reports_show_the_entitlement` |
| TC-SITE-065 | REQ-5.6 | TS-LEAVE-010 | Work week and leave period can be saved (2 cases) | Functional | Local + seed | `test_leave.py::test_leave_settings_can_be_saved` |
| TC-SITE-066 | REQ-6.3 | TS-REC-006 | Vacancies can be maintained | Functional | Local + seed | `test_hiring.py::test_vacancy_can_be_added_edited_and_deleted` |
| TC-SITE-067 | REQ-6.3 | TS-REC-006 | Vacancies enforce their required fields | Negative | Local + seed | `test_hiring.py::test_vacancy_required_fields` |
| TC-SITE-068 | REQ-6.4 | TS-REC-007 | A candidate goes from application to hired | Functional | Local + seed | `test_hiring.py::test_candidate_goes_from_application_to_hired` |
| TC-SITE-069 | REQ-6.4 | TS-REC-007 | A candidate can leave the process (3 cases) | Functional | Local + seed | `test_hiring.py::test_candidate_can_leave_the_process` |
| TC-SITE-070 | REQ-6.4 | TS-REC-007 | Candidate details are kept | Functional | Local + seed | `test_hiring.py::test_candidate_details_can_be_edited` |
| TC-SITE-071 | REQ-6.4 | TS-REC-007 | A candidate can be found and deleted | Functional | Local + seed | `test_hiring.py::test_candidate_can_be_found_and_deleted` |
| TC-SITE-072 | REQ-6.5 | TS-REC-008 | Anyone can apply for a published vacancy | Functional | Local + seed | `test_hiring.py::test_anyone_can_apply_for_a_published_vacancy` |
| TC-SITE-073 | REQ-10.2 | TS-LOGOUT-004 | The Back button shows nothing after logout | Security | Local + seed | `test_sign_in_and_dashboard.py::test_back_button_after_logout_shows_no_data` |
| TC-SITE-074 | REQ-12.1 | TS-TIME-001 | A supervisor approves or rejects a timesheet (2 cases) | Functional | Local + seed | `test_time.py::test_supervisor_decides_on_a_timesheet` |
| TC-SITE-075 | REQ-12.1 | TS-TIME-001 | A day can't have 25 hours | Boundary | Local + seed | `test_time.py::test_timesheet_rejects_impossible_hours` |
| TC-SITE-076 | REQ-12.2 | TS-TIME-002 | Projects and activities can be maintained | Functional | Local + seed | `test_time.py::test_project_can_be_added_given_an_activity_and_deleted` |
| TC-SITE-077 | REQ-12.2 | TS-TIME-002 | Projects enforce their required fields | Negative | Local + seed | `test_time.py::test_project_required_fields` |
| TC-SITE-078 | REQ-12.3 | TS-TIME-003 | Reports total the hours that were logged | Functional | Local + seed | `test_time.py::test_time_reports_include_logged_hours` |
| TC-SITE-079 | REQ-12.3 | TS-TIME-003 | The attendance summary runs | Functional | Local + seed | `test_time.py::test_attendance_summary_report` |
| TC-SITE-080 | REQ-12.4 | TS-TIME-004 | Punching in and out creates one record | Functional | Local + seed | `test_time.py::test_punch_in_and_out_is_recorded` |
| TC-SITE-081 | REQ-12.4 | TS-TIME-004 | Attendance records reach the supervisor and administrator | Functional | Local + seed | `test_time.py::test_supervisor_sees_and_admin_deletes_an_attendance_record` |
| TC-SITE-082 | REQ-12.4 | TS-TIME-004 | An administrator corrects an attendance record | Functional | Local + seed | `test_time.py::test_admin_corrects_an_attendance_record` |
| TC-SITE-083 | REQ-12.4 | TS-TIME-004 | Attendance settings are kept | Functional | Local + seed | `test_time.py::test_attendance_settings_are_saved` |
| TC-SITE-084 | REQ-12.4 | TS-TIME-004 | A future date has no attendance | Boundary | Local + seed | `test_time.py::test_future_attendance_date_shows_no_records` |
| TC-SITE-085 | REQ-13.1 | TS-CLAIM-001 | An employee cancels a claim | Functional | Local + seed | `test_claim.py::test_employee_can_cancel_a_claim` |
| TC-SITE-086 | REQ-13.1 | TS-CLAIM-001 | Expenses can be corrected | Functional | Local + seed | `test_claim.py::test_expense_can_be_edited_and_deleted` |
| TC-SITE-087 | REQ-13.1 | TS-CLAIM-001 | Claims enforce their required fields (2 cases) | Negative | Local + seed | `test_claim.py::test_claim_required_fields` |
| TC-SITE-088 | REQ-13.1 | TS-CLAIM-001 | An expense amount must be a number | Negative | Local + seed | `test_claim.py::test_expense_amount_must_be_a_number` |
| TC-SITE-089 | REQ-13.2 | TS-CLAIM-002 | A supervisor approves or rejects a claim (2 cases) | Functional | Local + seed | `test_claim.py::test_supervisor_decides_on_a_claim` |
| TC-SITE-090 | REQ-13.2 | TS-CLAIM-002 | An administrator creates a claim for an employee | Functional | Local + seed | `test_claim.py::test_admin_can_assign_a_claim` |
| TC-SITE-091 | REQ-14.1 | TS-PERF-001 | A performance review from start to finish | Functional | Local + seed | `test_performance.py::test_performance_review_from_start_to_finish` |
| TC-SITE-092 | REQ-14.1 | TS-PERF-001 | Reviews enforce their required fields | Negative | Local + seed | `test_performance.py::test_review_required_fields` |
| TC-SITE-093 | REQ-14.1 | TS-PERF-001 | Only the employee's supervisor can review them | Security | Local + seed | `test_performance.py::test_review_needs_a_supervisor_relationship` |
| TC-SITE-094 | REQ-14.2 | TS-PERF-002 | Feedback is logged and read | Functional | Local + seed | `test_performance.py::test_tracker_is_created_logged_and_read_by_the_employee` |
| TC-SITE-095 | REQ-14.2 | TS-PERF-002 | Trackers enforce their required fields | Negative | Local + seed | `test_performance.py::test_tracker_required_fields` |
| TC-SITE-096 | REQ-15.1 | TS-DIR-001 | The directory finds an employee | Functional | Local + seed | `test_people_and_posts.py::test_directory_finds_an_employee` |
| TC-SITE-097 | REQ-15.1 | TS-DIR-001 | The directory filters by job title | Functional | Local + seed | `test_people_and_posts.py::test_directory_filters_by_job_title` |
| TC-SITE-098 | REQ-15.2 | TS-BUZZ-001 | A colleague likes and comments on a post | Functional | Local + seed | `test_people_and_posts.py::test_post_is_seen_liked_and_commented_on_by_a_colleague` |
| TC-SITE-099 | REQ-15.2 | TS-BUZZ-001 | Authors can edit and delete their posts | Functional | Local + seed | `test_people_and_posts.py::test_post_can_be_edited_and_deleted_by_its_author` |
| TC-SITE-100 | REQ-16.1 | TS-MAINT-001 | Maintenance refuses a wrong password | Security | Local + seed | `test_people_and_posts.py::test_maintenance_refuses_a_wrong_password` |
| TC-SITE-101 | REQ-16.2 | TS-MAINT-002 | A former employee's data can be purged | Functional | Local + seed | `test_people_and_posts.py::test_former_employee_can_be_purged` |
| TC-SITE-102 | REQ-16.2 | TS-MAINT-002 | A current employee can't be purged | Security | Local + seed | `test_people_and_posts.py::test_current_employee_cannot_be_purged` |
| TC-SITE-103 | REQ-16.2 | TS-MAINT-002 | Candidates' data can be purged | Functional | Local + seed | `test_people_and_posts.py::test_candidates_of_a_vacancy_can_be_purged` |
| TC-SITE-104 | REQ-16.2 | TS-MAINT-002 | An employee's data can be downloaded | Functional | Local + seed | `test_people_and_posts.py::test_employee_data_can_be_downloaded` |
| TC-SITE-105 | REQ-17.1 | TS-SITE-001 | Every screen opens (124 cases) | Functional | Local + seed | `test_every_screen.py::test_screen_opens` |
| TC-SITE-106 | REQ-17.2 | TS-SITE-002 | Employees don't see administrator menus | Security | Local + seed | `test_sign_in_and_dashboard.py::test_employee_sees_only_their_own_menus` |
| TC-SITE-107 | REQ-17.2 | TS-SITE-002 | Employees can't open administrator screens by address (8 cases) | Security | Local + seed | `test_sign_in_and_dashboard.py::test_employee_cannot_open_admin_screens` |
| TC-SITE-108 | REQ-6.4 | TS-REC-007 | A hiring manager and an interviewer fill a vacancy | Functional | Local + seed | `test_hiring.py::test_hiring_manager_and_interviewer_fill_a_vacancy` |
| TC-SITE-109 | REQ-6.4 | TS-REC-007 | A hiring manager sees only their own candidates | Security | Local + seed | `test_hiring.py::test_hiring_manager_sees_only_their_own_candidates` |
| TC-SITE-110 | REQ-6.4 | TS-REC-007 | A hiring manager adds and deletes a candidate | Functional | Local + seed | `test_hiring.py::test_hiring_manager_adds_and_deletes_a_candidate` |
| TC-SITE-111 | REQ-6.4 | TS-REC-007 | An interviewer sees only the candidates they interview | Security | Local + seed | `test_hiring.py::test_interviewer_sees_only_the_candidates_they_interview` |
| TC-SITE-112 | REQ-6.4 | TS-REC-007 | An interviewer decides only on the interview | Functional | Local + seed | `test_hiring.py::test_interviewer_decides_only_on_the_interview` |
| TC-SITE-113 | REQ-6.4 | TS-REC-007 | Interview notes reach the hiring manager | Functional | Local + seed | `test_hiring.py::test_interview_notes_reach_the_hiring_manager` |
| TC-SITE-114 | REQ-12.2 | TS-TIME-002 | A project admin sees only their own projects | Security | Local + seed | `test_time.py::test_project_admin_sees_only_their_own_projects` |
| TC-SITE-115 | REQ-12.2 | TS-TIME-002 | A project admin maintains the activities | Functional | Local + seed | `test_time.py::test_project_admin_maintains_the_activities` |
| TC-SITE-116 | REQ-12.2 | TS-TIME-002 | A project admin can't add a project | Security | Local + seed | `test_time.py::test_project_admin_cannot_add_a_project` |
| TC-SITE-117 | REQ-12.3 | TS-TIME-003 | A project admin reports on logged hours | Functional | Local + seed | `test_time.py::test_project_admin_reports_on_logged_hours` |
| TC-SITE-118 | REQ-14.1 | TS-PERF-001 | A reviewer sees only their own reviews | Security | Local + seed | `test_performance.py::test_reviewer_sees_only_their_own_reviews` |
| TC-SITE-119 | REQ-14.1 | TS-PERF-001 | A reviewer saves a draft within the rating limits | Boundary | Local + seed | `test_performance.py::test_reviewer_saves_a_draft_within_the_rating_limits` |
| TC-SITE-120 | REQ-14.1 | TS-PERF-001 | A review can't be completed without a final rating | Negative | Local + seed | `test_performance.py::test_review_cannot_be_completed_without_a_final_rating` |
| TC-SITE-121 | REQ-17.2 | TS-SITE-002 | Specialists reach only their own screens (4 cases) | Security | Local + seed | `test_specialist_access.py::test_specialist_reaches_only_their_own_screens` |
| TC-ERR-001 | REQ-18.1 | TS-ERR-002 | A double-click adds one record (4 cases) | Negative | Local + seed | `test_human_error.py::test_double_click_adds_one_record` |
| TC-ERR-002 | REQ-18.1 | TS-ERR-001 | A double-click adds one employee when there's an ID | Negative | Local + seed | `test_human_error.py::test_double_click_adds_one_employee_with_an_id` |
| TC-ERR-003 | REQ-18.1 | TS-ERR-001 | A double-click books leave once | Negative | Local + seed | `test_human_error.py::test_double_click_books_leave_once` |
| TC-ERR-004 | REQ-18.2 | TS-ERR-003 | Timesheet hours stay within a day (5 cases) | Boundary | Local + seed | `test_human_error.py::test_timesheet_hours_limits` |
| TC-ERR-005 | REQ-18.2 | TS-ERR-003 | Expense amounts stay within limits (4 cases) | Boundary | Local + seed | `test_human_error.py::test_expense_amount_limits` |
| TC-ERR-006 | REQ-18.2 | TS-ERR-004 | A birth date in the future is refused | Negative | Local + seed | `test_human_error.py::test_birth_date_in_the_future_is_refused` |
| TC-ERR-007 | REQ-18.2 | TS-ERR-003 | An entitlement over the limit is refused | Boundary | Local + seed | `test_human_error.py::test_entitlement_over_the_limit_is_refused` |
| TC-ERR-008 | REQ-18.2 | TS-ERR-003 | An entitlement can't drop below the days used | Negative | Local + seed | `test_human_error.py::test_entitlement_cannot_drop_below_the_days_used` |
| TC-ERR-009 | REQ-18.3 | TS-ERR-005 | Names from any language are kept (3 cases) | Functional | Local + seed | `test_human_error.py::test_names_from_any_language_are_kept` |
| TC-ERR-010 | REQ-18.3 | TS-ERR-005 | HTML in a name is shown as text | Security | Local + seed | `test_human_error.py::test_html_in_a_name_is_shown_as_text` |
| TC-ERR-011 | REQ-18.3 | TS-ERR-006 | A name with an emoji is handled | Negative | Local + seed | `test_human_error.py::test_emoji_in_a_name_is_handled` |
| TC-ERR-012 | REQ-18.3 | TS-ERR-005 | A space before a username is removed | Negative | Local + seed | `test_human_error.py::test_space_before_a_username_is_removed` |
| TC-ERR-013 | REQ-18.4 | TS-ERR-007 | The leave balance is the limit | Boundary | Local + seed | `test_human_error.py::test_leave_balance_is_the_limit` |
| TC-ERR-014 | REQ-18.4 | TS-ERR-007 | Weekends don't use leave | Functional | Local + seed | `test_human_error.py::test_weekends_do_not_use_leave` |
| TC-ERR-015 | REQ-18.4 | TS-ERR-007 | Leave on a weekend only is refused | Negative | Local + seed | `test_human_error.py::test_weekend_only_leave_is_refused` |
| TC-ERR-016 | REQ-18.4 | TS-ERR-007 | Holidays don't use leave | Functional | Local + seed | `test_human_error.py::test_holidays_do_not_use_leave` |
| TC-ERR-017 | REQ-18.4 | TS-ERR-007 | Two half days make one day | Functional | Local + seed | `test_human_error.py::test_two_half_days_make_one_day` |
| TC-ERR-018 | REQ-18.4 | TS-ERR-007 | Leave across the year end needs both years | Boundary | Local + seed | `test_human_error.py::test_leave_across_the_year_end_needs_both_years` |
| TC-ERR-019 | REQ-18.5 | TS-ERR-008 | A half-filled form saves nothing (3 cases) | Negative | Local + seed | `test_human_error.py::test_half_filled_form_saves_nothing` |
| TC-ERR-020 | REQ-18.6 | TS-ERR-009 | Cancelled leave can't be approved from an old screen | Negative | Local + seed | `test_human_error.py::test_cancelled_leave_cannot_be_approved_from_an_old_screen` |
| TC-ERR-021 | REQ-18.6 | TS-ERR-010 | Saving from an old screen keeps the other change | Negative | Local + seed | `test_human_error.py::test_saving_from_an_old_screen_keeps_the_other_change` |
| TC-ERR-022 | REQ-18.6 | TS-ERR-009 | A disabled account is signed out | Security | Local + seed | `test_human_error.py::test_disabled_account_is_signed_out` |
| TC-ERR-023 | REQ-18.7 | TS-ERR-011 | Nobody can be their own supervisor | Negative | Local + seed | `test_human_error.py::test_nobody_can_be_their_own_supervisor` |
| TC-ERR-024 | REQ-18.7 | TS-ERR-011 | Two people can't supervise each other | Negative | Local + seed | `test_human_error.py::test_supervisors_cannot_form_a_circle` |
| TC-ERR-025 | REQ-18.7 | TS-ERR-011 | Administrators can't delete their own account | Negative | Local + seed | `test_human_error.py::test_own_account_cannot_be_deleted` |
| TC-ERR-026 | REQ-18.7 | TS-ERR-011 | A deleted job title stays on the employee | Functional | Local + seed | `test_human_error.py::test_deleted_job_title_stays_on_the_employee` |
| TC-ERR-027 | REQ-18.8 | TS-ERR-012 | An import names the row that failed | Negative | Local + seed | `test_human_error.py::test_import_names_the_failing_row` |
| TC-ERR-028 | REQ-18.8 | TS-ERR-012 | An import refuses the same person twice | Negative | Local + seed | `test_human_error.py::test_import_refuses_the_same_person_twice` |
| TC-ERR-029 | REQ-18.8 | TS-ERR-012 | An import refuses a missing column | Negative | Local + seed | `test_human_error.py::test_import_refuses_a_missing_column` |
| TC-ERR-030 | REQ-18.8 | TS-ERR-013 | An import reports values it can't read (2 cases) | Negative | Local + seed | `test_human_error.py::test_import_reports_values_it_cannot_read` |

---

# OrangeHRM-Python Port

These test cases are automated only. The first seven are the A/B parity tests (`python -m pytest -m parity`): each sends the same request to the original PHP OrangeHRM and to OrangeHRM-Python and compares the answers. The last four run the REST API tests against the port. The [test knowledge base](../knowledge-base/ab-parity.md) explains each parity test, and [testing two apps](../test-execution/dual-target.md) explains how to run them. **Runs against:** `Two apps` = both apps local and seeded, otherwise skipped.

| Test Case ID | Requirement ID | Scenario ID | Title | Test Type | Runs against | Automated test |
|---|---|---|---|---|---|---|
| TC-PAR-001 | REQ-19.1 | TS-PORT-001 | Every list-style read answers alike (106 cases) | Functional | Two apps | `tests/parity/test_parity.py::test_read_parity` |
| TC-PAR-002 | REQ-19.2 | TS-PORT-002 | Each role gets the same access (90 cases) | Security | Two apps | `tests/parity/test_parity.py::test_role_access_parity` |
| TC-PAR-003 | REQ-19.2 | TS-PORT-003 | Signed-out requests are refused alike (15 cases) | Security | Two apps | `tests/parity/test_parity.py::test_signed_out_parity` |
| TC-PAR-004 | REQ-19.3 | TS-PORT-004 | A record that doesn't exist is refused alike (7 cases) | Negative | Two apps | `tests/parity/test_parity.py::test_unknown_record_parity` |
| TC-PAR-005 | REQ-19.3 | TS-PORT-005 | An empty create is refused alike (10 cases) | Negative | Two apps | `tests/parity/test_parity.py::test_empty_create_parity` |
| TC-PAR-006 | REQ-19.4 | TS-PORT-006 | The comparison notices real differences | Functional | Any | `tests/parity/test_diff_engine.py::test_diff_engine_notices_real_differences` |
| TC-PAR-007 | REQ-19.4 | TS-PORT-006 | The comparison ignores noise | Functional | Any | `tests/parity/test_diff_engine.py::test_diff_engine_ignores_noise` |
| TC-PAR-008 | REQ-19.5 | TS-PORT-007 | The port refuses anonymous requests | Security | Any | `tests/api/test_api_auth.py::test_anonymous_request_is_rejected` |
| TC-PAR-009 | REQ-19.5 | TS-PORT-007 | The port's lists follow the response envelope (6 endpoints) | Functional | Any | `tests/api/test_api_contract.py::test_list_endpoint_follows_the_response_envelope` |
| TC-PAR-010 | REQ-19.5 | TS-PORT-007 | The port gives each role the access its role allows | Security | Local + seed | `tests/api/test_api_roles.py::test_role_access_matrix` |
| TC-PAR-011 | REQ-19.5 | TS-PORT-007 | The port keeps an employee consistent from create to delete | Functional | Local | `tests/api/test_api_crud.py::test_employee_full_lifecycle` |
