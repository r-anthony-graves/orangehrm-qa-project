# Employees and Leave

These tests change data and then confirm the change was really saved. They run only against a local OrangeHRM and clean up after themselves.

Source: [`test_personal_details.py`](../../tests/test_personal_details.py), [`test_leave_workflow.py`](../../tests/test_leave_workflow.py) · [All pages](README.md)

### My Info changes are still there after a reload

`test_my_info_update_persists_after_reload` · TC-MYINFO-003, TC-UI-002 · REQ-7.2, REQ-9.2

- **Checks:** changing your own middle name shows a success message, and the new value is still there after the page reloads.
- **Why it matters:** a success message alone doesn't prove anything was saved. Reloading gets the value from the server again.
- **Pass means:** the change was saved and read back.
- **Fail means:** the save failed, or it reported success without keeping the change.
- **Limits:** it covers one field on the form.
- **Latest result:** passed locally in Chromium, Firefox and WebKit (December 16, 2026), skipped on the public demo because it changes data. The test puts the original name back afterwards.

### Editing an employee saves the change

`test_pim_edit_employee_saves_changes` · TC-PIM-007 · REQ-3.4

- **Checks:** an administrator edits another employee's middle name, saves, reloads, and sees the new value.
- **Why it matters:** HR staff rely on employee records staying accurate after an edit.
- **Pass means:** the edit was saved to that employee's record.
- **Fail means:** the edit was lost, or the record couldn't be opened or saved.
- **Limits:** it opens the record by its address, so it doesn't cover finding the employee in the list first.
- **Latest result:** passed locally in Chromium, Firefox and WebKit (December 16, 2026), skipped on the public demo because it changes data. It uses a temporary employee, which is deleted afterwards.

![Employee record showing the saved middle name, Edited](images/employee-edit-saved.png)

### Supervisor approves an employee's leave request

`test_supervisor_approves_employee_leave_request` · TC-LEAVE-004, TC-LEAVE-005 · REQ-5.2, REQ-5.4

- **Checks:** a complete business process with two people signed in separately:
  1. The employee applies for one day of annual leave and sees it as **Pending Approval**.
  2. Their supervisor finds the request, sees the right employee's name, and approves it.
  3. The request leaves the supervisor's approval list.
  4. The employee sees the leave as **Scheduled**.
- **Why it matters:** each page could work by itself while the handover between people is broken. This proves the whole process.
- **Pass means:** the request reached the right supervisor, and the decision reached the employee.
- **Fail means:** the step that failed shows where the process broke: applying, finding, approving, or updating the employee's view.
- **Limits:** it covers approval only. Rejection, half days and running out of leave aren't tested.
- **Latest result:** passed locally in Chromium, Firefox and WebKit (December 16, 2026), skipped on the public demo because it changes data. The test cancels the request afterwards.

In this screenshot, the employee sees the approved request (comment starting `e2e-`) as Scheduled. The cancelled rows are left over from earlier test runs.

![Employee's leave list showing the approved request as Scheduled](images/leave-approved.png)
