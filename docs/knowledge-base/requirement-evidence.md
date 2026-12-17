# Requirement Evidence

These tests walk through the main screens and save a screenshot for each requirement, so a reviewer can see the proof. They're broader and shallower than the other tests: most confirm that a screen opens and shows the right controls.

Source: [`test_requirement_screenshots.py`](../../tests/test_requirement_screenshots.py) · [All pages](README.md)

### Main menu shows the expected modules

`test_navigation_menu_requirement_screenshot` · TC-DASH-002 · REQ-2.2

- **Checks:** Admin, PIM, Leave, Time, Recruitment and My Info are all visible in the menu, and clicking each one opens its page.
- **Why it matters:** a missing menu item cuts people off from part of the system.
- **Pass means:** an administrator can see and open all six modules.
- **Fail means:** a module is missing, renamed or turned off, or its page didn't open.
- **Limits:** it checks the heading of each page, not everything on it.
- **Latest result:** passed on the public demo and locally, in Chromium, Firefox and WebKit (December 17, 2026).

### Employee screens

`test_pim_requirement_screenshots` · TC-PIM-002, TC-PIM-004, TC-PIM-005, TC-PIM-006 · REQ-3.1, REQ-3.2, REQ-3.3, REQ-3.4

- **Checks:** the employee list has a **Search** button, the Add Employee page opens, and saving it empty shows "Required".
- **Why it matters:** employee records shouldn't be created without a name.
- **Pass means:** the screens open, and the empty form was stopped.
- **Fail means:** a screen didn't open, or the empty form wasn't flagged.
- **Limits:** it doesn't run a search or open a record to edit. [Another test](employees-and-leave.md#editing-an-employee-saves-the-change) covers editing.
- **Latest result:** passed on the public demo and locally, in Chromium, Firefox and WebKit (December 16, 2026).

### Admin screens

`test_admin_requirement_screenshots` · TC-ADMIN-002, TC-ADMIN-003, TC-ADMIN-005 · REQ-4.1, REQ-4.2, REQ-4.3

- **Checks:** the user list has a **Search** button and columns for username, role, employee name and status, **Add** opens the Add User form, and saving it empty shows "Required".
- **Why it matters:** an incomplete account could have no role or no owner.
- **Pass means:** the screens open, and the empty form was stopped.
- **Fail means:** a screen didn't open, or the empty form wasn't flagged.
- **Limits:** one "Required" message is enough to pass, so it doesn't prove that every field is checked.
- **Latest result:** passed on the public demo and locally, in Chromium, Firefox and WebKit (December 17, 2026).

### Leave screens

`test_leave_requirement_screenshots` · TC-LEAVE-001, TC-LEAVE-002, TC-LEAVE-003 · REQ-5.1, REQ-5.2, REQ-5.3

- **Checks:** the Leave module and the Apply Leave page open, and the page shows a Leave Type field.
- **Why it matters:** employees need to reach this form to request time off.
- **Pass means:** both pages open and the field is shown.
- **Fail means:** a page didn't open, or the field is missing.
- **Limits:** it doesn't submit an empty form, so it doesn't prove that the fields are required. The [leave workflow test](employees-and-leave.md#supervisor-approves-an-employees-leave-request) submits a real request.
- **Latest result:** passed on the public demo and locally, in Chromium, Firefox and WebKit (December 16, 2026).

### Recruitment screens

`test_recruitment_requirement_screenshots` · TC-REC-001, TC-REC-002 · REQ-6.1, REQ-6.2

- **Checks:** the candidate list has a **Search** button, and **Add** opens the Add Candidate form.
- **Why it matters:** these are the two starting points for recruitment work.
- **Pass means:** both screens open.
- **Fail means:** a screen or button is missing.
- **Limits:** saving and validation are covered by the [recruitment tests](recruitment.md).
- **Latest result:** passed on the public demo and locally, in Chromium, Firefox and WebKit (December 16, 2026).

### My Info screens

`test_my_info_requirement_screenshots` · TC-MYINFO-001, TC-MYINFO-002 · REQ-7.1, REQ-7.2

- **Checks:** My Info opens on Personal Details, and its **Save** button is enabled.
- **Why it matters:** employees need to be able to view and correct their own details.
- **Pass means:** the page opens and offers a way to save.
- **Fail means:** the page didn't open, or saving is turned off.
- **Limits:** it doesn't save anything. [Another test](employees-and-leave.md#my-info-changes-are-still-there-after-a-reload) does.
- **Latest result:** passed on the public demo and locally, in Chromium, Firefox and WebKit (December 16, 2026).

### Validation and layout

`test_validation_and_usability_requirement_screenshots` · TC-VAL-001, TC-VAL-004, TC-UI-001, TC-UI-004 · REQ-8.1, REQ-8.2, REQ-9.1, REQ-9.2

- **Checks:** an empty Add User form shows "Required", mismatched passwords show "Passwords do not match", and the employee list has an **Add** button.
- **Why it matters:** clear messages help people fix mistakes themselves.
- **Pass means:** both messages and the button appeared.
- **Fail means:** a message or the button is missing.
- **Limits:** the layout screenshots are for a person to review, because the test doesn't judge the layout. It also doesn't check password strength, which is [tested through the API](api-validation-and-data.md#weak-password-is-rejected).
- **Latest result:** passed on the public demo and locally, in Chromium, Firefox and WebKit (December 16, 2026).

### Protected pages stay closed after logout

`test_logout_restricted_access_requirement_screenshot` · TC-LOGOUT-002 · REQ-10.2

- **Checks:** after logging out, opening the Dashboard address directly shows the login page.
- **Why it matters:** without this, the next person at a shared computer could open the previous user's pages.
- **Pass means:** the session really ended, and the Dashboard couldn't be opened.
- **Fail means:** a page could be opened after logout. Treat it as a possible security problem.
- **Limits:** it opens one address directly. It doesn't press the browser's Back button.
- **Latest result:** passed on the public demo and locally, in Chromium, Firefox and WebKit (December 16, 2026).
