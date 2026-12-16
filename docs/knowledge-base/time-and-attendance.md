# Time and Attendance

Timesheets, projects, reports, and punching in and out.

These tests run only against a local OrangeHRM with the [seed data](../database/seed-data.md). They create temporary employees and records, and delete them afterwards.

Source: [`test_time.py`](../../tests/site/test_time.py) · [All pages](README.md)

### A supervisor approves or rejects a timesheet

`test_supervisor_decides_on_a_timesheet` · TC-SITE-074 · REQ-12.1

- **Checks:** an employee logs eight hours and submits them. Their supervisor approves or rejects the timesheet, and the employee sees the decision.
- **Why it matters:** pay and billing can depend on approved hours.
- **Pass means:** both decisions reach the employee.
- **Fail means:** the failed step shows where it broke: entering, submitting or deciding.
- **Latest result:** all 2 cases passed locally in Chromium (December 16, 2026).

### A day can't have 25 hours

`test_timesheet_rejects_impossible_hours` · TC-SITE-075 · REQ-12.1

- **Checks:** 25:00 is refused with a message.
- **Why it matters:** a typing mistake would distort every report.
- **Pass means:** the limit is enforced.
- **Fail means:** impossible hours are accepted.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Projects and activities can be maintained

`test_project_can_be_added_given_an_activity_and_deleted` · TC-SITE-076 · REQ-12.2

- **Checks:** a project is added for a customer, given an activity and deleted.
- **Why it matters:** people can only log time against a project with an activity.
- **Pass means:** each step was saved.
- **Fail means:** projects can't be set up.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Projects enforce their required fields

`test_project_required_fields` · TC-SITE-077 · REQ-12.2

- **Checks:** a blank form marks the name and customer.
- **Why it matters:** time couldn't be billed without a customer.
- **Pass means:** both are marked.
- **Fail means:** incomplete projects could be saved.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Reports total the hours that were logged

`test_time_reports_include_logged_hours` · TC-SITE-078 · REQ-12.3

- **Checks:** 6:30 on a timesheet appears as 6.50 hours in both the employee and project reports.
- **Why it matters:** reports are only useful if their totals are right.
- **Pass means:** both totals match what was entered.
- **Fail means:** a report miscounts or misses hours.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### The attendance summary runs

`test_attendance_summary_report` · TC-SITE-079 · REQ-12.3

- **Checks:** the summary for one employee names them and shows a total.
- **Why it matters:** managers use it to review attendance.
- **Pass means:** the report runs for the right person.
- **Fail means:** the report fails or shows someone else.
- **Limits:** It doesn't check the total, because the employee has only just punched in.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Punching in and out creates one record

`test_punch_in_and_out_is_recorded` · TC-SITE-080 · REQ-12.4

- **Checks:** both notes appear together in the employee's attendance record.
- **Why it matters:** a missing half makes the hours worked unknown.
- **Pass means:** in and out belong to the same record.
- **Fail means:** a punch was lost or recorded separately.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Attendance records reach the supervisor and administrator

`test_supervisor_sees_and_admin_deletes_an_attendance_record` · TC-SITE-081 · REQ-12.4

- **Checks:** the supervisor sees the employee's record, and an administrator deletes it.
- **Why it matters:** others need to check attendance and remove mistakes.
- **Pass means:** both can do their part.
- **Fail means:** the record isn't visible or can't be removed.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### An administrator corrects an attendance record

`test_admin_corrects_an_attendance_record` · TC-SITE-082 · REQ-12.4

- **Checks:** a changed note is still there after the list is opened again.
- **Why it matters:** people forget to punch in or out.
- **Pass means:** the correction was saved.
- **Fail means:** mistakes can't be corrected.
- **Limits:** It changes the note, not the time.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Attendance settings are kept

`test_attendance_settings_are_saved` · TC-SITE-083 · REQ-12.4

- **Checks:** a changed setting is still changed after reopening the page.
- **Why it matters:** it decides who may edit attendance.
- **Pass means:** the setting was stored.
- **Fail means:** the setting has no lasting effect.
- **Limits:** It covers one of three settings, then restores it. It doesn't test the setting's effect.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### A future date has no attendance

`test_future_attendance_date_shows_no_records` · TC-SITE-084 · REQ-12.4

- **Checks:** a date next year shows "No Records Found".
- **Why it matters:** the date filter must really be used.
- **Pass means:** only the chosen date is searched.
- **Fail means:** the filter is ignored.
- **Latest result:** passed locally in Chromium (December 16, 2026).
