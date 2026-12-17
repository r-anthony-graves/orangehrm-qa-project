# Claims and Performance

Two processes that pass between an employee, their supervisor and an administrator, and what a reviewer can do.

These tests run only against a local OrangeHRM with the [seed data](../database/seed-data.md). They create temporary employees and records, and delete them afterwards.

Source: [`test_claim.py`](../../tests/site/test_claim.py), [`test_performance.py`](../../tests/site/test_performance.py) · [All pages](README.md)

### An employee cancels a claim

`test_employee_can_cancel_a_claim` · TC-SITE-085 · REQ-13.1

- **Checks:** a cancelled claim shows as **Cancelled**.
- **Why it matters:** a mistaken claim shouldn't reach the supervisor.
- **Pass means:** the cancellation was saved.
- **Fail means:** the claim stays active.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Expenses can be corrected

`test_expense_can_be_edited_and_deleted` · TC-SITE-086 · REQ-13.1

- **Checks:** an expense is changed from 10.00 to 20.00 and then deleted.
- **Why it matters:** amounts must be correct before a claim is submitted.
- **Pass means:** both changes were saved.
- **Fail means:** wrong amounts can't be fixed.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Claims enforce their required fields

`test_claim_required_fields` · TC-SITE-087 · REQ-13.1

- **Checks:** blank forms mark the event and currency, and the employee when assigning a claim.
- **Why it matters:** a claim without a currency can't be paid.
- **Pass means:** each required field is marked.
- **Fail means:** incomplete claims could be created.
- **Latest result:** all 2 cases passed locally in Chromium (December 16, 2026).

### An expense amount must be a number

`test_expense_amount_must_be_a_number` · TC-SITE-088 · REQ-13.1

- **Checks:** "ten" is refused as an amount.
- **Why it matters:** totals can't be calculated from words.
- **Pass means:** the form explains the problem.
- **Fail means:** text is accepted as money.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### A supervisor approves or rejects a claim

`test_supervisor_decides_on_a_claim` · TC-SITE-089 · REQ-13.2

- **Checks:** an employee submits a claim for 120.50, their supervisor decides, and the employee sees the result.
- **Why it matters:** this is the step that controls spending.
- **Pass means:** both decisions reach the employee.
- **Fail means:** the failed step shows where it broke.
- **Limits:** Paying an approved claim isn't covered.
- **Latest result:** all 2 cases passed locally in Chromium (December 16, 2026).

### An administrator creates a claim for an employee

`test_admin_can_assign_a_claim` · TC-SITE-090 · REQ-13.2

- **Checks:** the claim appears in the list under the right employee and amount.
- **Why it matters:** HR records expenses for people who can't.
- **Pass means:** the claim belongs to the right person.
- **Fail means:** the claim is lost or assigned wrongly.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### A performance review from start to finish

`test_performance_review_from_start_to_finish` · TC-SITE-091 · REQ-14.1

- **Checks:** an administrator starts a review, the employee rates themselves, the supervisor rates them and closes it, and the employee sees **Completed**.
- **Why it matters:** three people depend on each other's steps.
- **Pass means:** the whole process works.
- **Fail means:** the failed step shows where it broke.
- **Limits:** It uses one performance goal and one set of ratings.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Reviews enforce their required fields

`test_review_required_fields` · TC-SITE-092 · REQ-14.1

- **Checks:** a blank review marks all five required fields.
- **Why it matters:** a review without dates or a reviewer can't be completed.
- **Pass means:** all five are marked.
- **Fail means:** incomplete reviews could be started.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Only the employee's supervisor can review them

`test_review_needs_a_supervisor_relationship` · TC-SITE-093 · REQ-14.1

- **Checks:** someone who isn't the employee's supervisor isn't offered as a reviewer.
- **Why it matters:** ratings are confidential.
- **Pass means:** the choice is limited correctly.
- **Fail means:** anyone could be given access to someone's review.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Feedback is logged and read

`test_tracker_is_created_logged_and_read_by_the_employee` · TC-SITE-094 · REQ-14.2

- **Checks:** an administrator creates a tracker, the supervisor adds an entry, and the employee reads it.
- **Why it matters:** feedback only helps if it arrives.
- **Pass means:** the entry reached the employee.
- **Fail means:** the failed step shows where it broke.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Trackers enforce their required fields

`test_tracker_required_fields` · TC-SITE-095 · REQ-14.2

- **Checks:** a blank tracker marks its name, employee and reviewers.
- **Why it matters:** a tracker without people has no use.
- **Pass means:** all three are marked.
- **Fail means:** incomplete trackers could be saved.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### A reviewer sees only their own reviews

`test_reviewer_sees_only_their_own_reviews` · TC-SITE-118 · REQ-14.1

- **Checks:** the list shows only the review assigned to them. Both addresses of another reviewer's review are refused.
- **Why it matters:** reviews are among the most sensitive records in an HR system.
- **Pass means:** other reviews are hidden and also blocked.
- **Fail means:** a reviewer can read someone else's review.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### A reviewer saves a draft within the rating limits

`test_reviewer_saves_a_draft_within_the_rating_limits` · TC-SITE-119 · REQ-14.1

- **Checks:** a rating of 11 is refused when the maximum is 10. A rating of 7 with a comment is saved as a draft, and is still there when the review is opened again.
- **Why it matters:** a review is rarely written in one sitting.
- **Pass means:** the limit works and the draft is kept, with the review **In Progress**.
- **Fail means:** impossible ratings are accepted, or a reviewer loses their work.
- **Limits:** The lower limit isn't checked. It doesn't check whether the employee can see the draft.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### A review can't be completed without a final rating

`test_review_cannot_be_completed_without_a_final_rating` · TC-SITE-120 · REQ-14.1

- **Checks:** choosing **Complete** without the final fields marks all three as required, and the review stays **Activated**.
- **Why it matters:** a review without a final rating doesn't tell the employee where they stand.
- **Pass means:** incomplete reviews stay open.
- **Fail means:** a review can be closed without a result.
- **Latest result:** passed locally in Chromium (December 16, 2026).
