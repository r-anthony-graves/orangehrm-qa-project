# Leave Management

Requests, decisions, entitlements and reports. Balances, weekends, holidays and half days are in [Human error](human-error.md#the-leave-balance-is-the-limit). The approval workflow is described in [Employees and leave](employees-and-leave.md#supervisor-approves-an-employees-leave-request).

These tests run only against a local OrangeHRM with the [seed data](../database/seed-data.md). They create temporary employees and records, and delete them afterwards.

Source: [`test_leave.py`](../../tests/site/test_leave.py) · [All pages](README.md)

### The same day can't be requested twice

`test_overlapping_leave_is_refused` · TC-SITE-055 · REQ-5.2

- **Checks:** a second request for the same day is refused with a warning.
- **Why it matters:** double bookings would use up leave twice.
- **Pass means:** the overlap was found.
- **Fail means:** one day off could be counted twice.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### The end date can't be before the start date

`test_apply_leave_rejects_dates_in_the_wrong_order` · TC-SITE-056 · REQ-5.2

- **Checks:** an end date before the start date shows an error.
- **Why it matters:** a negative period can't be approved or counted.
- **Pass means:** the dates are checked.
- **Fail means:** impossible periods are accepted.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Without leave to take, nobody can apply

`test_employee_without_entitlement_cannot_apply` · TC-SITE-057 · REQ-5.2

- **Checks:** a new employee with no entitlement is told there's no leave balance.
- **Why it matters:** they should learn this before filling in a form.
- **Pass means:** the message is shown.
- **Fail means:** people can request leave they don't have, or get no explanation.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Leave type and dates are required

`test_apply_leave_required_fields` · TC-SITE-058 · REQ-5.3

- **Checks:** a blank request marks the leave type and both dates.
- **Why it matters:** a supervisor can't decide on an incomplete request.
- **Pass means:** all three are marked.
- **Fail means:** incomplete requests could be sent.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### A supervisor rejects a leave request

`test_supervisor_rejects_a_leave_request` · TC-SITE-059 · REQ-5.5

- **Checks:** the supervisor rejects the request, and the employee sees **Rejected**.
- **Why it matters:** the employee must learn of the decision before making plans.
- **Pass means:** the decision reached the employee.
- **Fail means:** the employee may believe the leave was granted.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### An employee cancels their own request

`test_employee_cancels_their_own_request` · TC-SITE-060 · REQ-5.5

- **Checks:** a cancelled request shows as **Cancelled**.
- **Why it matters:** plans change.
- **Pass means:** the cancellation was saved.
- **Fail means:** the request stays active.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### An administrator assigns leave

`test_admin_assigns_leave` · TC-SITE-061 · REQ-5.5

- **Checks:** leave assigned by an administrator appears in the employee's own list.
- **Why it matters:** HR records leave for people who were ill or couldn't apply.
- **Pass means:** the leave reached the right employee.
- **Fail means:** assigned leave is lost.
- **Limits:** The date is in the past, so the leave shows as **Taken**.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Entitlements can be maintained

`test_entitlement_can_be_added_edited_and_deleted` · TC-SITE-062 · REQ-5.6

- **Checks:** seven days are granted, changed to nine, and deleted.
- **Why it matters:** this number decides how much leave someone can take.
- **Pass means:** each change was saved.
- **Fail means:** leave balances can't be trusted.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Entitlements enforce their required fields

`test_entitlement_required_fields` · TC-SITE-063 · REQ-5.6

- **Checks:** a blank form marks the employee, leave type and amount.
- **Why it matters:** an incomplete entitlement belongs to nobody.
- **Pass means:** all three are marked.
- **Fail means:** incomplete entitlements could be saved.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Leave reports show the entitlement

`test_leave_reports_show_the_entitlement` · TC-SITE-064 · REQ-5.6

- **Checks:** five granted days appear in both the administrator's and the employee's report.
- **Why it matters:** both sides must see the same balance.
- **Pass means:** the reports agree with what was granted.
- **Fail means:** a report shows a wrong balance or none.
- **Limits:** It checks the entitlement, not pending or used leave.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Work week and leave period can be saved

`test_leave_settings_can_be_saved` · TC-SITE-065 · REQ-5.6

- **Checks:** both settings forms save successfully.
- **Why it matters:** every leave calculation depends on them.
- **Pass means:** the forms work.
- **Fail means:** the settings can't be saved.
- **Limits:** Nothing is changed, because the settings affect everyone's leave.
- **Latest result:** all 2 cases passed locally in Chromium (December 16, 2026).
