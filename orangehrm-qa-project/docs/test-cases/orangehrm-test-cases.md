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
