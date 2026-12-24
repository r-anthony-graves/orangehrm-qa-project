# OrangeHRM QA Portfolio Requirements

## Project Purpose

The purpose of this QA portfolio project is to demonstrate manual software testing skills using the OrangeHRM open-source Human Resource Management application.

This portfolio shows the ability to:

* Understand software requirements
* Create test scenarios
* Design manual test cases
* Execute tests
* Report defects
* Connect requirements to test cases and bug reports

OrangeHRM is a good project for a QA portfolio because it includes realistic business workflows such as login, employee management, admin user management, leave requests, recruitment, and personal information updates.

---

# Epic 1: User Login and Authentication

## Requirement 1.1: Valid User Login

**User story US-LOGIN-001:** As a registered user, I want to log in with a valid username and password so that I can reach my OrangeHRM dashboard.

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

**User story US-LOGIN-002:** As a system owner, I want incorrect credentials to be rejected with an error so that protected data is not exposed.

**Requirement:**
The system shall prevent login when the user enters an incorrect username or password.

**Acceptance Criteria:**

* The system displays an error message when login credentials are invalid.
* The user remains on the login page.
* The password field does not reveal the password.
* The system does not allow access to the dashboard.

---

## Requirement 1.3: Required Login Fields

**User story US-LOGIN-003:** As a user, I want to be told when the username or password is missing so that I can correct the form before signing in.

**Requirement:**
The system shall require both username and password fields before login.

**Acceptance Criteria:**

* If the username field is empty, the system displays a required field message.
* If the password field is empty, the system displays a required field message.
* The user cannot log in with blank required fields.

---

## Requirement 1.4: Password Recovery and Change

**User story US-LOGIN-004:** As a user, I want to change my own password so that my account stays secure.

**Requirement:**
Users shall be able to change their own password and open the password reset page.

**Acceptance Criteria:**

* Changing a password requires the current one.
* The new password works at the next sign-in, and the old one doesn't.
* The sign-in page links to the password reset page.

---

# Epic 2: Dashboard Navigation

## Requirement 2.1: Dashboard Loads After Login

**User story US-DASH-001:** As a logged-in user, I want to see the dashboard after signing in so that I know the login worked and can start work.

**Requirement:**
The system shall display the dashboard after a successful login.

**Acceptance Criteria:**

* The dashboard page loads successfully.
* The dashboard displays visible widgets or sections.
* The left navigation menu is visible.
* The logged-in user can access available modules from the menu.

---

## Requirement 2.2: Navigation Menu Access

**User story US-DASH-002:** As a logged-in user, I want to open my available modules from the side menu so that I can move around the application.

**Requirement:**
The system shall allow users to navigate to available OrangeHRM modules from the side menu.

**Acceptance Criteria:**

* The user can select menu items such as **Admin**, **PIM**, **Leave**, **Time**, **Recruitment**, and **My Info**.
* The selected module page loads correctly.
* The page title matches the selected menu item.
* The system does not display broken or blank pages.

---

## Requirement 2.3: Shortcuts and Menu Search

**User story US-DASH-003:** As a logged-in user, I want shortcuts to my common tasks so that I can reach them quickly.

**Requirement:**
The dashboard shortcuts, menu search and About window shall work as labelled.

**Acceptance Criteria:**

* Each Quick Launch shortcut opens its screen.
* Searching the side menu shows only matching modules.
* About shows the installed version.

---

# Epic 3: Employee Management — PIM Module

## Requirement 3.1: Add New Employee

**User story US-PIM-001:** As an HR administrator, I want to add a new employee so that their record exists from day one.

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

**User story US-PIM-003:** As an HR administrator, I want mandatory employee fields to be enforced so that incomplete records are not saved.

**Requirement:**
The system shall require mandatory fields when adding a new employee.

**Acceptance Criteria:**

* The first name field is required.
* The last name field is required.
* The system displays validation messages when required fields are blank.
* The employee record is not saved until required fields are completed.

---

## Requirement 3.3: Search Employee

**User story US-PIM-002:** As an HR administrator, I want to search employees by name or employee id so that I can find a record quickly.

**Requirement:**
The system shall allow an authorized user to search for an employee by name or employee ID.

**Acceptance Criteria:**

* The user can enter an employee name or ID in the search fields.
* The system displays matching employee records.
* If no employee is found, the system displays a clear no-records message.
* Search results should match the entered search criteria.

---

## Requirement 3.4: Edit Employee Information

**User story US-PIM-004:** As an HR administrator, I want to update an employee's information so that records stay accurate.

**Requirement:**
The system shall allow an authorized user to update employee information.

**Acceptance Criteria:**

* The user can open an existing employee profile.
* The user can update editable employee fields.
* The user can save changes.
* The updated information remains visible after saving.

---

## Requirement 3.5: Employee Profile Records

**User story US-PIM-005:** As an HR administrator, I want to maintain every part of an employee's profile so that the record is complete.

**Requirement:**
Authorized users shall be able to maintain every section of an employee's profile.

**Acceptance Criteria:**

* Records in each profile section can be added, edited and deleted.
* Required fields are enforced.
* Contact and job details are kept after saving.
* Files and pictures of allowed types can be uploaded.

---

## Requirement 3.6: Ending Employment and Deleting Employees

**User story US-PIM-006:** As an HR administrator, I want to end or remove employee records so that the list shows who really works here.

**Requirement:**
Authorized users shall be able to terminate, reactivate and delete employees.

**Acceptance Criteria:**

* A terminated employee can be reactivated.
* One or several employees can be deleted.
* Deleted employees no longer appear in searches.

---

## Requirement 3.7: Employee Reports

**User story US-PIM-007:** As an HR administrator, I want to define my own employee reports so that I can answer questions without exporting everything.

**Requirement:**
Authorized users shall be able to define, run and delete employee reports.

**Acceptance Criteria:**

* A report shows the chosen columns.
* A report can be deleted.

---

# Epic 4: Admin User Management

## Requirement 4.1: View System Users

**User story US-ADMIN-001:** As a system administrator, I want to view system user accounts so that I can manage who has access.

**Requirement:**
The system shall allow an authorized admin user to view system user accounts.

**Acceptance Criteria:**

* The admin user can access the **Admin** module.
* The system displays a list of system users.
* The user list includes details such as username, user role, employee name, and status.
* The admin can search or filter system users.

---

## Requirement 4.2: Add System User

**User story US-ADMIN-002:** As a system administrator, I want to create a system user with a role and status so that a person can sign in with the right access.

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

**User story US-ADMIN-003:** As a system administrator, I want required user fields and matching passwords to be enforced so that broken accounts are not created.

**Requirement:**
The system shall validate required fields when creating a new user.

**Acceptance Criteria:**

* Required fields display validation messages if left blank.
* The system does not save incomplete user records.
* Password and confirm password fields must match.
* The system displays an error if passwords do not match.

---

## Requirement 4.4: Disable and Delete System Users

**User story US-ADMIN-004:** As a system administrator, I want to disable or delete accounts so that people who leave lose access.

**Requirement:**
Admin users shall be able to withdraw a user's access.

**Acceptance Criteria:**

* A disabled user cannot sign in.
* A deleted user no longer exists.

---

## Requirement 4.5: Shared Lists

**User story US-ADMIN-005:** As a system administrator, I want to maintain the lists other screens choose from so that users pick from correct options.

**Requirement:**
Authorized users shall be able to maintain the lists used across OrangeHRM, such as job titles, leave types and locations.

**Acceptance Criteria:**

* Items can be added, edited and deleted.
* Deleting asks for confirmation.
* Required fields, length limits and unique names are enforced.

---

## Requirement 4.6: Organization and System Settings

**User story US-ADMIN-006:** As a system administrator, I want to configure OrangeHRM for my organization so that it matches how we work.

**Requirement:**
Admin users shall be able to maintain the organization's details and system settings.

**Acceptance Criteria:**

* Changes are kept after saving.
* Required settings are enforced.
* Switching a module off removes it from the menu.

---

# Epic 5: Leave Management

## Requirement 5.1: View Leave Module

**User story US-LEAVE-001:** As a user, I want to open the Leave module so that I can do my leave tasks.

**Requirement:**
The system shall allow users to access the Leave module.

**Acceptance Criteria:**

* The **Leave** module opens from the navigation menu.
* The page title or content confirms the user is in the Leave section.
* Available leave options are visible based on user permissions.

---

## Requirement 5.2: Apply for Leave

**User story US-LEAVE-002:** As an employee, I want to submit a leave request so that my time off can be approved.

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

**User story US-LEAVE-003:** As an employee, I want to be told which leave fields are missing so that I do not submit an incomplete request.

**Requirement:**
The system shall require mandatory fields before submitting a leave request.

**Acceptance Criteria:**

* The user must select a leave type.
* The user must select a leave date.
* The system displays validation messages for missing required fields.
* The leave request is not submitted until required fields are completed.

---

## Requirement 5.4: Approve Leave Request

**User story US-LEAVE-004:** As a supervisor, I want to approve a direct report's leave request so that their time off is confirmed.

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

**User story US-LEAVE-005:** As a supervisor, I want to reject leave that can't be granted so that the employee knows where they stand.

**Requirement:**
Leave shall be rejected, cancelled or assigned by the people allowed to do so.

**Acceptance Criteria:**

* A supervisor can reject a request, and the employee sees it.
* An employee can cancel their own request.
* An administrator can assign leave directly.

---

## Requirement 5.6: Leave Entitlements, Reports and Settings

**User story US-LEAVE-006:** As an HR administrator, I want to manage how much leave people have so that balances are right.

**Requirement:**
Authorized users shall be able to manage entitlements and see leave balances.

**Acceptance Criteria:**

* Entitlements can be added, edited and deleted.
* Leave reports show the entitlement.
* The work week and leave period can be saved.

---

# Epic 6: Recruitment Module

## Requirement 6.1: View Recruitment Candidates

**User story US-REC-001:** As a recruiter, I want to view candidate records so that I can follow the hiring pipeline.

**Requirement:**
The system shall allow authorized users to view candidate records in the Recruitment module.

**Acceptance Criteria:**

* The user can open the **Recruitment** module.
* The system displays candidate records if available.
* The user can search or filter candidates.
* The page loads without errors.

---

## Requirement 6.2: Add Candidate

**User story US-REC-002:** As a recruiter, I want to add a candidate so that their application is tracked.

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

**User story US-REC-003:** As a recruiter, I want to manage vacancies so that candidates can apply for real positions.

**Requirement:**
Authorized users shall be able to add, edit and delete vacancies.

**Acceptance Criteria:**

* A vacancy can be added, edited and deleted.
* Required fields are enforced.

---

## Requirement 6.4: Hiring Process

**User story US-REC-004:** As a recruiter, I want to move candidates through each hiring step so that everyone knows where they stand.

**Requirement:**
Recruiters shall be able to take a candidate from application to a final decision.

**Acceptance Criteria:**

* Each step leads to the right status.
* Hiring creates an employee.
* A candidate can be rejected, fail an interview or decline an offer.
* Hiring managers see only candidates for their own vacancies, and interviewers only those they interview.

---

## Requirement 6.5: Public Job Applications

**User story US-REC-005:** As a job applicant, I want to apply online without an account so that I can be considered for the job.

**Requirement:**
Anyone shall be able to apply for a published vacancy without signing in.

**Acceptance Criteria:**

* Published vacancies are listed publicly.
* An application appears in Recruitment.

---

# Epic 7: My Info Module

## Requirement 7.1: View Personal Information

**User story US-MYINFO-001:** As a logged-in user, I want to view my personal information so that I can check what HR holds about me.

**Requirement:**
The system shall allow a logged-in user to view their personal information.

**Acceptance Criteria:**

* The user can open the **My Info** module.
* The system displays the user’s personal details.
* The information is readable and organized.
* The page loads without errors.

---

## Requirement 7.2: Update Personal Information

**User story US-MYINFO-002:** As a logged-in user, I want to update my editable personal details so that my record stays current.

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

**User story US-VAL-001:** As a user, I want clear messages when required fields are blank so that I know what to fix.

**Requirement:**
The system shall display validation messages when required fields are left blank.

**Acceptance Criteria:**

* Required fields are clearly marked or validated.
* Error messages appear near the related field.
* The user understands what needs to be corrected.
* The system prevents saving incomplete forms.

---

## Requirement 8.2: Invalid Data Validation

**User story US-VAL-002:** As a user, I want invalid formats to be refused so that bad data does not reach the system.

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

**User story US-UI-001:** As a user, I want a consistent layout across modules so that I do not have to relearn each screen.

**Requirement:**
The system shall display a consistent layout across OrangeHRM modules.

**Acceptance Criteria:**

* Navigation remains consistent across pages.
* Buttons and form fields are aligned properly.
* Text is readable.
* Pages do not appear broken, cut off, or overlapping.

---

## Requirement 9.2: Button and Link Functionality

**User story US-UI-002:** As a user, I want buttons and links to do what their labels say so that I can trust the interface.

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

**User story US-LOGOUT-001:** As a logged-in user, I want to log out so that my session ends.

**Requirement:**
The system shall allow a logged-in user to log out successfully.

**Acceptance Criteria:**

* The user can access the logout option from the user menu.
* The system logs the user out.
* The system redirects the user to the login page.
* The user cannot access the dashboard after logout without logging in again.

---

## Requirement 10.2: Restricted Access After Logout

**User story US-LOGOUT-002:** As a system owner, I want protected pages to be blocked after logout so that nobody can reuse a closed session.

**Requirement:**
The system shall prevent access to protected pages after logout.

**Acceptance Criteria:**

* After logout, the user should not be able to return to protected pages using the browser back button.
* The system should require login again before accessing protected pages.
* Protected pages should not display user data after logout.

---

# Epic 11: REST API

## Requirement 11.1: Authenticated API Access

**User story US-API-001:** As a system owner, I want the REST API to serve data only to authenticated callers so that data cannot be read anonymously.

**Requirement:**
The system shall only serve REST API data to authenticated users.

**Acceptance Criteria:**

* An API request without a session is rejected with HTTP 401 and a JSON error.
* The rejection does not include any record data.
* Wrong credentials do not produce an authenticated session.
* A valid session can read the same endpoint.

---

## Requirement 11.2: Consistent API Response Contract

**User story US-API-002:** As an API consumer, I want list responses to follow one documented structure so that my client can parse them reliably.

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

**User story US-API-003:** As an API consumer, I want invalid input to be rejected naming the offending field so that I can fix the request.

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

**User story US-API-004:** As an API consumer, I want data to stay consistent across create, read, update and delete so that integrations can rely on it.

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

**User story US-API-005:** As a system owner, I want API access and data limited by user role so that users see only what they are allowed to.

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

**User story US-TIME-001:** As an employee, I want to submit my hours for approval so that my work is recorded.

**Requirement:**
Employees shall be able to submit timesheets for their supervisor's decision.

**Acceptance Criteria:**

* A supervisor can approve or reject a submitted timesheet, and the employee sees the decision.
* Impossible hours are refused.

---

## Requirement 12.2: Projects and Activities

**User story US-TIME-002:** As a project administrator, I want to set up projects and activities so that people can log time against them.

**Requirement:**
Authorized users shall be able to maintain projects and their activities.

**Acceptance Criteria:**

* A project can be added, given an activity and deleted.
* A project admin maintains the activities of their own projects only.
* Required fields are enforced.

---

## Requirement 12.3: Time and Attendance Reports

**User story US-TIME-003:** As a manager, I want reports of hours worked so that I can see where time goes.

**Requirement:**
Reports shall show the hours that were recorded.

**Acceptance Criteria:**

* Employee and project reports total the logged hours.
* The attendance summary lists the employee.

---

## Requirement 12.4: Attendance

**User story US-TIME-004:** As an employee, I want to punch in and out so that my attendance is recorded.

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

**User story US-CLAIM-001:** As an employee, I want to claim my work expenses so that I get paid back.

**Requirement:**
Employees shall be able to create claims, record expenses and cancel a claim.

**Acceptance Criteria:**

* Expenses can be added, edited and deleted.
* Required fields and amounts are checked.
* A claim can be cancelled.

---

## Requirement 13.2: Decide and Assign Claims

**User story US-CLAIM-002:** As a supervisor, I want to approve or reject my team's claims so that only valid expenses are paid.

**Requirement:**
Supervisors shall decide on claims, and administrators shall be able to create them for employees.

**Acceptance Criteria:**

* A supervisor can approve or reject a claim, and the employee sees the decision.
* An administrator can assign a claim to an employee.

---

# Epic 14: Performance Management

## Requirement 14.1: Performance Reviews

**User story US-PERF-001:** As an HR administrator, I want to run performance reviews so that employees get structured feedback.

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

**User story US-PERF-002:** As a supervisor, I want to log progress during the year so that reviews are based on evidence.

**Requirement:**
Reviewers shall be able to log notes about an employee's performance over time.

**Acceptance Criteria:**

* A reviewer can add a log entry.
* The employee can read it.
* Required fields are enforced.

---

# Epic 15: Directory and Buzz

## Requirement 15.1: Employee Directory

**User story US-DIR-001:** As an employee, I want to look up colleagues so that I know who to contact.

**Requirement:**
Users shall be able to find colleagues in the directory.

**Acceptance Criteria:**

* Searching by name finds the employee.
* Filtering by job title shows only people with that title.

---

## Requirement 15.2: Buzz News Feed

**User story US-BUZZ-001:** As an employee, I want to share news with colleagues so that we stay connected.

**Requirement:**
Users shall be able to post, like and comment in Buzz.

**Acceptance Criteria:**

* A colleague can see, like and comment on a post.
* Authors can edit and delete their own posts.

---

# Epic 16: Maintenance

## Requirement 16.1: Protected Maintenance Area

**User story US-MAINT-001:** As a system owner, I want maintenance tasks to need the password again so that an unattended session can't destroy data.

**Requirement:**
Maintenance shall ask for the administrator's password again.

**Acceptance Criteria:**

* A wrong password is refused.

---

## Requirement 16.2: Purge and Export Personal Data

**User story US-MAINT-002:** As a data protection officer, I want personal data to be purged or exported on request so that we meet privacy obligations.

**Requirement:**
Administrators shall be able to purge and export personal data.

**Acceptance Criteria:**

* Only former employees can be purged.
* Purged names are no longer stored.
* An employee's data can be downloaded.

---

# Epic 17: Site-Wide Checks

## Requirement 17.1: Every Screen Opens

**User story US-SITE-001:** As a user, I want every screen to open without errors so that I can rely on the whole application.

**Requirement:**
Every screen shall open without an error.

**Acceptance Criteria:**

* The right heading is shown.
* The screen's main content is shown.
* No request made by the screen fails unexpectedly.

---

## Requirement 17.2: Screens Limited by Role

**User story US-SITE-002:** As a system owner, I want screens limited by role so that employees can't reach administrator functions.

**Requirement:**
Employees shall not be able to see or open administrator screens.

**Acceptance Criteria:**

* Administrator modules aren't in an employee's menu.
* Typing a screen's address is refused.
* Project admins, hiring managers, interviewers and reviewers can open only the screens their role needs.

---

# Epic 18: Human Error

## Requirement 18.1: Clicking Twice

**User story US-ERR-001:** As an employee, I want a double-click on Save to count once so that nothing is entered twice by accident.

**Requirement:**
A double-click on a Save, Create or Apply button shall save one record.

**Acceptance Criteria:**

* One employee, candidate, claim or expense is saved.
* Leave is booked once.

---

## Requirement 18.2: Typing Slips

**User story US-ERR-002:** As an employee, I want impossible numbers and dates pointed out so that I can correct them before they are saved.

**Requirement:**
The system shall refuse numbers and dates that can't be right, and say what is allowed.

**Acceptance Criteria:**

* Hours in a day stay under 24, and minutes under 60.
* Expense amounts are above zero and have at most two decimals.
* Leave entitlements stay within the limit and above the days already used.
* A birth date isn't in the future.

---

## Requirement 18.3: Messy Text

**User story US-ERR-003:** As an HR administrator, I want names kept exactly as people write them so that records are correct in any language.

**Requirement:**
The system shall store text as it was typed, or say which part of it isn't allowed.

**Acceptance Criteria:**

* Accents, apostrophes and other alphabets are kept.
* HTML in a name is shown as text.
* A space typed before a username doesn't stop the person from signing in.
* Characters that can't be stored are explained.

---

## Requirement 18.4: Asking for Too Much Leave

**User story US-ERR-004:** As an employee, I want to be told when I ask for more leave than I have so that I don't plan time off I can't take.

**Requirement:**
Leave shall be counted in working days and limited to the balance of each leave year.

**Acceptance Criteria:**

* A request above the balance is refused.
* Weekends and holidays aren't counted.
* Half days add up to a whole day.
* Leave across two years needs enough days in both.

---

## Requirement 18.5: Leaving Partway

**User story US-ERR-005:** As an HR administrator, I want an unfinished form to save nothing so that half-entered records don't appear.

**Requirement:**
Leaving a form before saving shall not create a record.

**Acceptance Criteria:**

* Refreshing the page, going back and cancelling all leave no record behind.

---

## Requirement 18.6: Working From an Old Screen

**User story US-ERR-006:** As a supervisor, I want to be stopped when my screen is out of date so that I don't undo something that has just changed.

**Requirement:**
An action from a screen that is out of date shall not override a newer change.

**Acceptance Criteria:**

* Leave that has been cancelled can't be approved.
* Another person's change isn't erased.
* A disabled account can't continue to the next page.

---

## Requirement 18.7: Choosing the Wrong Person or Record

**User story US-ERR-007:** As an HR administrator, I want choices that make no sense to be unavailable so that a slip doesn't break the reporting line or lock me out.

**Requirement:**
The system's forms shall not offer or accept a choice that contradicts existing records.

**Acceptance Criteria:**

* Nobody can be their own supervisor.
* Two people can't supervise each other.
* An administrator can't delete their own account.
* Deleting a job title doesn't remove it from the people who hold it.

---

## Requirement 18.8: Choosing the Wrong File

**User story US-ERR-008:** As an HR administrator, I want an import to say what it couldn't read so that I can correct the file.

**Requirement:**
An import shall add only correct rows, and report every row or value it couldn't use.

**Acceptance Criteria:**

* Rows with a missing name are counted and numbered.
* The same employee ID isn't imported twice.
* A file with a missing column is refused.
* Values that can't be read are reported.

---

# Epic 19: OrangeHRM-Python Port

[OrangeHRM-Python](https://github.com/r-anthony-graves/orangehrm-python) is a port that replaces the original PHP OrangeHRM 5.9.1. These requirements say what "replaces" means: a client written for one app works with the other. They are checked by the same suite, against both apps at once. See [testing two apps](../test-execution/dual-target.md).

---

## Requirement 19.1: The Port Answers Reads Like the Original

**User story US-PORT-001:** As an integrator, I want the port to answer every read request the way the original does so that my client works against either app without changes.

**Requirement:**
The port shall answer each list-style read of the REST API with the same status, content type and response shape as the original.

**Acceptance Criteria:**

* All 106 list-style read operations of the REST API reference are compared.
* Status code, content type and the fields of the JSON, with the kind of value in each, match.
* Ids, dates, names and totals are not compared, because two installations never share them.
* Neither app changes: only reads are sent.

---

## Requirement 19.2: The Port Gives Each Role the Same Access

**User story US-PORT-002:** As a system owner, I want the port to allow and refuse exactly what the original does so that moving to it opens no data and closes no job.

**Requirement:**
The port shall grant and refuse access to each endpoint exactly as the original does, for every role and for a signed-out caller.

**Acceptance Criteria:**

* An employee, supervisor, hiring manager, interviewer, project administrator and reviewer get the same status and shape from both apps for 15 endpoints.
* A caller who isn't signed in gets the same refusal from both apps for the same 15 endpoints.

---

## Requirement 19.3: The Port Refuses Bad Requests the Same Way

**User story US-PORT-003:** As an API consumer, I want the same mistake to give the same error from both apps so that my error handling keeps working.

**Requirement:**
The port shall refuse a request for a missing record and an empty create request with the same status and message as the original.

**Acceptance Criteria:**

* Asking for an id that doesn't exist gives the same status and message for seven kinds of record.
* Posting an empty body to ten create endpoints gives the same list of missing fields. Nothing is created.

---

## Requirement 19.4: The Comparison Can Fail

**User story US-PORT-004:** As a QA lead, I want proof that the parity check reports real differences and ignores harmless ones so that a clean result means something.

**Requirement:**
The comparison shall report a real difference between two answers and shall not report differences in data.

**Acceptance Criteria:**

* A different status, content type, missing field, changed kind of value and different error message are each reported.
* Different ids, names, dates, totals and list lengths are not reported, and an empty field fits any value.

---

## Requirement 19.5: The Port Meets the Same API Requirements

**User story US-PORT-005:** As a system owner, I want the port to pass the API tests that the original passes so that its behaviour is proved on its own, not only by likeness.

**Requirement:**
The port shall meet the REST API requirements of Epic 11 when the same tests are run against it.

**Acceptance Criteria:**

* Anonymous requests are refused, and list responses follow the documented envelope.
* Each role reaches only what its role allows.
* Create, read, update and delete keep data consistent.
* A full suite run on a fresh port matches an accepted baseline (763 passed, 13 expected failures, none failed).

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
* `test-plan/orangehrm-test-plan.md`
* `test-scenarios/test-scenarios.md`
* `test-cases/orangehrm-test-cases.md`
* `bug-reports/README.md`
* `test-execution/test-execution-summary.md`
* `traceability/requirements-traceability-matrix.md`
* `exploratory-testing/exploratory-charters.md`
* `evidence/screenshots/`
* `evidence/screen-recordings/`

---

# Portfolio Goal

By testing these OrangeHRM requirements, this QA portfolio will demonstrate the ability to test real business workflows, validate forms, report defects clearly, and connect user stories and requirements to test cases and results.
