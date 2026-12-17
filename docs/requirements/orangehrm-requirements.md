# OrangeHRM QA Portfolio Requirements

## Project Purpose

The purpose of this QA portfolio project is to demonstrate manual software testing skills using the OrangeHRM open-source Human Resource Management application.

This portfolio shows the ability to:

* Understand software requirements
* Create test scenarios
* Design manual test cases
* Execute tests
* Report defects
* Organize QA work using Jira and VS Code
* Connect requirements to test cases and bug reports

OrangeHRM is a good project for a QA portfolio because it includes realistic business workflows such as login, employee management, admin user management, leave requests, recruitment, and personal information updates.

---

# Epic 1: User Login and Authentication

## Requirement 1.1: Valid User Login

**Requirement:**
The system shall allow a registered user to log in using a valid username and password.

**Acceptance Criteria:**

* The user can enter a valid username.
* The user can enter a valid password.
* The user can click the **Login** button.
* The system redirects the user to the OrangeHRM dashboard.
* The dashboard displays after successful login.

---

## Requirement 1.2: Invalid Login Error

**Requirement:**
The system shall prevent login when the user enters an incorrect username or password.

**Acceptance Criteria:**

* The system displays an error message when login credentials are invalid.
* The user remains on the login page.
* The password field does not reveal the password.
* The system does not allow access to the dashboard.

---

## Requirement 1.3: Required Login Fields

**Requirement:**
The system shall require both username and password fields before login.

**Acceptance Criteria:**

* If the username field is empty, the system displays a required field message.
* If the password field is empty, the system displays a required field message.
* The user cannot log in with blank required fields.

---

## Requirement 1.4: Password Recovery and Change

**Requirement:**
Users shall be able to change their own password and open the password reset page.

**Acceptance Criteria:**

* Changing a password requires the current one.
* The new password works at the next sign-in, and the old one doesn't.
* The sign-in page links to the password reset page.

---

# Epic 2: Dashboard Navigation

## Requirement 2.1: Dashboard Loads After Login

**Requirement:**
The system shall display the dashboard after a successful login.

**Acceptance Criteria:**

* The dashboard page loads successfully.
* The dashboard displays visible widgets or sections.
* The left navigation menu is visible.
* The logged-in user can access available modules from the menu.

---

## Requirement 2.2: Navigation Menu Access

**Requirement:**
The system shall allow users to navigate to available OrangeHRM modules from the side menu.

**Acceptance Criteria:**

* The user can select menu items such as **Admin**, **PIM**, **Leave**, **Time**, **Recruitment**, and **My Info**.
* The selected module page loads correctly.
* The page title matches the selected menu item.
* The system does not display broken or blank pages.

---

## Requirement 2.3: Shortcuts and Menu Search

**Requirement:**
The dashboard shortcuts, menu search and About window shall work as labelled.

**Acceptance Criteria:**

* Each Quick Launch shortcut opens its screen.
* Searching the side menu shows only matching modules.
* About shows the installed version.

---

# Epic 3: Employee Management — PIM Module

## Requirement 3.1: Add New Employee

**Requirement:**
The system shall allow an authorized user to add a new employee in the PIM module.

**Acceptance Criteria:**

* The user can open the **PIM** module.
* The user can select **Add Employee**.
* The user can enter the employee’s first name and last name.
* The user can save the employee record.
* The system displays a confirmation message or opens the employee profile after saving.

---

## Requirement 3.2: Required Employee Fields

**Requirement:**
The system shall require mandatory fields when adding a new employee.

**Acceptance Criteria:**

* The first name field is required.
* The last name field is required.
* The system displays validation messages when required fields are blank.
* The employee record is not saved until required fields are completed.

---

## Requirement 3.3: Search Employee

**Requirement:**
The system shall allow an authorized user to search for an employee by name or employee ID.

**Acceptance Criteria:**

* The user can enter an employee name or ID in the search fields.
* The system displays matching employee records.
* If no employee is found, the system displays a clear no-records message.
* Search results should match the entered search criteria.

---

## Requirement 3.4: Edit Employee Information

**Requirement:**
The system shall allow an authorized user to update employee information.

**Acceptance Criteria:**

* The user can open an existing employee profile.
* The user can update editable employee fields.
* The user can save changes.
* The updated information remains visible after saving.

---

## Requirement 3.5: Employee Profile Records

**Requirement:**
Authorized users shall be able to maintain every section of an employee's profile.

**Acceptance Criteria:**

* Records in each profile section can be added, edited and deleted.
* Required fields are enforced.
* Contact and job details are kept after saving.
* Files and pictures of allowed types can be uploaded.

---

## Requirement 3.6: Ending Employment and Deleting Employees

**Requirement:**
Authorized users shall be able to terminate, reactivate and delete employees.

**Acceptance Criteria:**

* A terminated employee can be reactivated.
* One or several employees can be deleted.
* Deleted employees no longer appear in searches.

---

## Requirement 3.7: Employee Reports

**Requirement:**
Authorized users shall be able to define, run and delete employee reports.

**Acceptance Criteria:**

* A report shows the chosen columns.
* A report can be deleted.

---

# Epic 4: Admin User Management

## Requirement 4.1: View System Users

**Requirement:**
The system shall allow an authorized admin user to view system user accounts.

**Acceptance Criteria:**

* The admin user can access the **Admin** module.
* The system displays a list of system users.
* The user list includes details such as username, user role, employee name, and status.
* The admin can search or filter system users.

---

## Requirement 4.2: Add System User

**Requirement:**
The system shall allow an authorized admin user to create a new system user account.

**Acceptance Criteria:**

* The admin can select **Add User**.
* The admin can enter required user details.
* The admin can assign a user role.
* The admin can set user status.
* The system saves the new user when all required fields are valid.

---

## Requirement 4.3: Required Fields for New User

**Requirement:**
The system shall validate required fields when creating a new user.

**Acceptance Criteria:**

* Required fields display validation messages if left blank.
* The system does not save incomplete user records.
* Password and confirm password fields must match.
* The system displays an error if passwords do not match.

---

## Requirement 4.4: Disable and Delete System Users

**Requirement:**
Admin users shall be able to withdraw a user's access.

**Acceptance Criteria:**

* A disabled user cannot sign in.
* A deleted user no longer exists.

---

## Requirement 4.5: Shared Lists

**Requirement:**
Authorized users shall be able to maintain the lists used across OrangeHRM, such as job titles, leave types and locations.

**Acceptance Criteria:**

* Items can be added, edited and deleted.
* Deleting asks for confirmation.
* Required fields, length limits and unique names are enforced.

---

## Requirement 4.6: Organization and System Settings

**Requirement:**
Admin users shall be able to maintain the organization's details and system settings.

**Acceptance Criteria:**

* Changes are kept after saving.
* Required settings are enforced.
* Switching a module off removes it from the menu.

---

# Epic 5: Leave Management

## Requirement 5.1: View Leave Module

**Requirement:**
The system shall allow users to access the Leave module.

**Acceptance Criteria:**

* The **Leave** module opens from the navigation menu.
* The page title or content confirms the user is in the Leave section.
* Available leave options are visible based on user permissions.

---

## Requirement 5.2: Apply for Leave

**Requirement:**
The system shall allow an eligible user to submit a leave request.

**Acceptance Criteria:**

* The user can select a leave type.
* The user can choose a valid leave date or date range.
* The user can enter comments if needed.
* The user can submit the request.
* The system displays a success or confirmation message.

---

## Requirement 5.3: Required Leave Fields

**Requirement:**
The system shall require mandatory fields before submitting a leave request.

**Acceptance Criteria:**

* The user must select a leave type.
* The user must select a leave date.
* The system displays validation messages for missing required fields.
* The leave request is not submitted until required fields are completed.

---

## Requirement 5.4: Approve Leave Request

**Requirement:**
The system shall allow a supervisor to approve a leave request submitted by a direct report.

**Acceptance Criteria:**

* A submitted request starts as **Pending Approval**.
* The supervisor sees the direct report's pending request in the Leave List.
* The supervisor can approve it, and the system confirms the update.
* The approved request leaves the pending queue.
* The employee sees the request as **Scheduled** (approved future leave).

---

## Requirement 5.5: Reject, Cancel and Assign Leave

**Requirement:**
Leave shall be rejected, cancelled or assigned by the people allowed to do so.

**Acceptance Criteria:**

* A supervisor can reject a request, and the employee sees it.
* An employee can cancel their own request.
* An administrator can assign leave directly.

---

## Requirement 5.6: Leave Entitlements, Reports and Settings

**Requirement:**
Authorized users shall be able to manage entitlements and see leave balances.

**Acceptance Criteria:**

* Entitlements can be added, edited and deleted.
* Leave reports show the entitlement.
* The work week and leave period can be saved.

---

# Epic 6: Recruitment Module

## Requirement 6.1: View Recruitment Candidates

**Requirement:**
The system shall allow authorized users to view candidate records in the Recruitment module.

**Acceptance Criteria:**

* The user can open the **Recruitment** module.
* The system displays candidate records if available.
* The user can search or filter candidates.
* The page loads without errors.

---

## Requirement 6.2: Add Candidate

**Requirement:**
The system shall allow an authorized user to add a new candidate.

**Acceptance Criteria:**

* The user can select **Add Candidate**.
* The user can enter required candidate information.
* The user can upload or attach a resume if the option is available.
* The system saves the candidate record.
* The new candidate appears in the candidate list.

---

## Requirement 6.3: Manage Vacancies

**Requirement:**
Authorized users shall be able to add, edit and delete vacancies.

**Acceptance Criteria:**

* A vacancy can be added, edited and deleted.
* Required fields are enforced.

---

## Requirement 6.4: Hiring Process

**Requirement:**
Recruiters shall be able to take a candidate from application to a final decision.

**Acceptance Criteria:**

* Each step leads to the right status.
* Hiring creates an employee.
* A candidate can be rejected, fail an interview or decline an offer.
* Hiring managers see only candidates for their own vacancies, and interviewers only those they interview.

---

## Requirement 6.5: Public Job Applications

**Requirement:**
Anyone shall be able to apply for a published vacancy without signing in.

**Acceptance Criteria:**

* Published vacancies are listed publicly.
* An application appears in Recruitment.

---

# Epic 7: My Info Module

## Requirement 7.1: View Personal Information

**Requirement:**
The system shall allow a logged-in user to view their personal information.

**Acceptance Criteria:**

* The user can open the **My Info** module.
* The system displays the user’s personal details.
* The information is readable and organized.
* The page loads without errors.

---

## Requirement 7.2: Update Personal Information

**Requirement:**
The system shall allow a user to update editable personal information fields.

**Acceptance Criteria:**

* The user can edit fields that are available for update.
* The user can save changes.
* The system displays a confirmation message.
* Updated information remains after saving and refreshing the page.

---

# Epic 8: Validation and Error Handling

## Requirement 8.1: Required Field Validation

**Requirement:**
The system shall display validation messages when required fields are left blank.

**Acceptance Criteria:**

* Required fields are clearly marked or validated.
* Error messages appear near the related field.
* The user understands what needs to be corrected.
* The system prevents saving incomplete forms.

---

## Requirement 8.2: Invalid Data Validation

**Requirement:**
The system shall prevent users from entering invalid data where specific formats are required.

**Acceptance Criteria:**

* Date fields accept only valid dates.
* Email fields require a valid email format when applicable.
* Password fields follow system password rules.
* The system displays helpful error messages for invalid input.

---

# Epic 9: User Interface and Usability

## Requirement 9.1: Page Layout Consistency

**Requirement:**
The system shall display a consistent layout across OrangeHRM modules.

**Acceptance Criteria:**

* Navigation remains consistent across pages.
* Buttons and form fields are aligned properly.
* Text is readable.
* Pages do not appear broken, cut off, or overlapping.

---

## Requirement 9.2: Button and Link Functionality

**Requirement:**
The system shall ensure buttons and links perform their expected actions.

**Acceptance Criteria:**

* Save buttons save entered data.
* Cancel buttons return the user to the previous page or clear the action.
* Search buttons return matching results.
* Reset buttons clear search filters where available.
* Links do not lead to broken pages.

---

# Epic 10: Logout and Session Handling

## Requirement 10.1: User Logout

**Requirement:**
The system shall allow a logged-in user to log out successfully.

**Acceptance Criteria:**

* The user can access the logout option from the user menu.
* The system logs the user out.
* The system redirects the user to the login page.
* The user cannot access the dashboard after logout without logging in again.

---

## Requirement 10.2: Restricted Access After Logout

**Requirement:**
The system shall prevent access to protected pages after logout.

**Acceptance Criteria:**

* After logout, the user should not be able to return to protected pages using the browser back button.
* The system should require login again before accessing protected pages.
* Protected pages should not display user data after logout.

---

# Epic 11: REST API

## Requirement 11.1: Authenticated API Access

**Requirement:**
The system shall only serve REST API data to authenticated users.

**Acceptance Criteria:**

* An API request without a session is rejected with HTTP 401 and a JSON error.
* The rejection does not include any record data.
* Wrong credentials do not produce an authenticated session.
* A valid session can read the same endpoint.

---

## Requirement 11.2: Consistent API Response Contract

**Requirement:**
The system shall return list data in a consistent, documented JSON structure.

**Acceptance Criteria:**

* List endpoints return `data`, `meta.total` and `rels`.
* `meta.total` is never smaller than the page returned.
* Employee records include the identifying fields (`empNumber`, `firstName`, `lastName`, `employeeId`).
* `limit` and `offset` return non-overlapping pages with a stable total.
* The name filter returns only matching employees.

---

## Requirement 11.3: API Input Validation

**Requirement:**
The system shall reject invalid API input with an error that names the offending field.

**Acceptance Criteria:**

* Invalid query parameters return HTTP 422 listing the invalid keys.
* Invalid request bodies return HTTP 422 listing the invalid fields.
* A rejected request creates no data.
* An unknown API path returns HTTP 404.
* The password policy is enforced by the API, not only by the UI.

---

## Requirement 11.4: Data Lifecycle and Integrity

**Requirement:**
The system shall keep data consistent across create, read, update and delete operations.

**Acceptance Criteria:**

* A created record can be read back with the same values.
* An update is persisted, not just acknowledged.
* Unique values (employee ID, job title) cannot be duplicated.
* A deleted record can no longer be read, and the record count is restored.
* Deleting a record that does not exist reports "not found".

---

## Requirement 11.5: Role-Based API Access

**Requirement:**
The system shall limit API access and data to what each user role allows.

**Acceptance Criteria:**

* Admin-only endpoints (user management, review administration) return HTTP 403 to every other role.
* Recruitment endpoints are available only to the hiring side (Hiring Manager, Interviewer).
* An employee (ESS) cannot list other employees.
* A Supervisor sees only their own team.
* An Interviewer sees only the candidates on their interview panel.
* A Project Admin sees the projects they administer; a Reviewer sees their assigned review.
* A disabled account cannot log in.

---

# Epic 12: Time and Attendance

## Requirement 12.1: Timesheets

**Requirement:**
Employees shall be able to submit timesheets for their supervisor's decision.

**Acceptance Criteria:**

* A supervisor can approve or reject a submitted timesheet, and the employee sees the decision.
* Impossible hours are refused.

---

## Requirement 12.2: Projects and Activities

**Requirement:**
Authorized users shall be able to maintain projects and their activities.

**Acceptance Criteria:**

* A project can be added, given an activity and deleted.
* A project admin maintains the activities of their own projects only.
* Required fields are enforced.

---

## Requirement 12.3: Time and Attendance Reports

**Requirement:**
Reports shall show the hours that were recorded.

**Acceptance Criteria:**

* Employee and project reports total the logged hours.
* The attendance summary lists the employee.

---

## Requirement 12.4: Attendance

**Requirement:**
Employees shall be able to punch in and out, and authorized users to view and correct the records.

**Acceptance Criteria:**

* Punching in and out creates one record.
* A supervisor sees their team's records.
* An administrator can correct and delete records.
* Attendance settings can be changed.

---

# Epic 13: Claims

## Requirement 13.1: Submit Expense Claims

**Requirement:**
Employees shall be able to create claims, record expenses and cancel a claim.

**Acceptance Criteria:**

* Expenses can be added, edited and deleted.
* Required fields and amounts are checked.
* A claim can be cancelled.

---

## Requirement 13.2: Decide and Assign Claims

**Requirement:**
Supervisors shall decide on claims, and administrators shall be able to create them for employees.

**Acceptance Criteria:**

* A supervisor can approve or reject a claim, and the employee sees the decision.
* An administrator can assign a claim to an employee.

---

# Epic 14: Performance Management

## Requirement 14.1: Performance Reviews

**Requirement:**
Administrators shall be able to start reviews that the employee and their supervisor complete.

**Acceptance Criteria:**

* The employee and the supervisor can each give ratings.
* The supervisor closes the review with a final rating.
* Only the employee's own supervisor can be the reviewer.
* Reviewers see only their own reviews.
* Required fields are enforced.

---

## Requirement 14.2: Performance Trackers

**Requirement:**
Reviewers shall be able to log notes about an employee's performance over time.

**Acceptance Criteria:**

* A reviewer can add a log entry.
* The employee can read it.
* Required fields are enforced.

---

# Epic 15: Directory and Buzz

## Requirement 15.1: Employee Directory

**Requirement:**
Users shall be able to find colleagues in the directory.

**Acceptance Criteria:**

* Searching by name finds the employee.
* Filtering by job title shows only people with that title.

---

## Requirement 15.2: Buzz News Feed

**Requirement:**
Users shall be able to post, like and comment in Buzz.

**Acceptance Criteria:**

* A colleague can see, like and comment on a post.
* Authors can edit and delete their own posts.

---

# Epic 16: Maintenance

## Requirement 16.1: Protected Maintenance Area

**Requirement:**
Maintenance shall ask for the administrator's password again.

**Acceptance Criteria:**

* A wrong password is refused.

---

## Requirement 16.2: Purge and Export Personal Data

**Requirement:**
Administrators shall be able to purge and export personal data.

**Acceptance Criteria:**

* Only former employees can be purged.
* Purged names are no longer stored.
* An employee's data can be downloaded.

---

# Epic 17: Site-Wide Checks

## Requirement 17.1: Every Screen Opens

**Requirement:**
Every screen shall open without an error.

**Acceptance Criteria:**

* The right heading is shown.
* The screen's main content is shown.
* No request made by the screen fails unexpectedly.

---

## Requirement 17.2: Screens Limited by Role

**Requirement:**
Employees shall not be able to see or open administrator screens.

**Acceptance Criteria:**

* Administrator modules aren't in an employee's menu.
* Typing a screen's address is refused.
* Project admins, hiring managers, interviewers and reviewers can open only the screens their role needs.

---

# Requirement Priority

## High Priority

* Login and logout
* Add employee
* Search employee
* Required field validation
* Admin user management
* Leave request submission

## Medium Priority

* Recruitment candidate management
* My Info updates
* Dashboard navigation
* Search and filter behavior

## Low Priority

* Layout consistency
* Button alignment
* Minor usability issues
* Informational messages

---

# Suggested Portfolio Deliverables


This requirements document connects to the following QA portfolio folders and files:

* `requirements/orangehrm-requirements.md`
* `jira/epic.md`
* `jira/user-stories.md`
* `jira/acceptance-criteria.md`
* `test-scenarios/test-scenarios.md`
* `test-cases/orangehrm-test-cases.md`
* `bug-reports/orangehrm-bug-reports.md`
* `test-execution/test-execution-summary.md`
* `traceability/requirements-traceability-matrix.md`
* `exploratory-testing/exploratory-charters.md`
* `evidence/screenshots/`
* `evidence/screen-recordings/`

---

# Portfolio Goal

By testing these OrangeHRM requirements, this QA portfolio will demonstrate the ability to test real business workflows, validate forms, report defects clearly, and connect requirements to test cases and Jira work items.
