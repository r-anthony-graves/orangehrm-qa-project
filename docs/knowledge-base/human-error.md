# Human Error

What happens when people click twice, mistype, ask for too much leave, stop halfway, work from an old screen, or pick the wrong person or file.

Each mistake was first tried by hand, and the test was written from what happened. The leave tests follow the [leave rules](../requirements/leave-rules.md) OrangeHRM applies.

These tests run only against a local OrangeHRM with the [seed data](../database/seed-data.md). They create temporary employees and records, and delete them afterwards.

Source: [`test_human_error.py`](../../tests/site/test_human_error.py) · [All pages](README.md)

### A double-click adds one record

`test_double_click_adds_one_record` · TC-ERR-001 · REQ-18.1

- **Checks:** Save is double-clicked for a new employee without an ID, a candidate, a claim and an expense. One record should be saved each time.
- **Why it matters:** people double-click out of habit. A doubled expense can be paid twice.
- **Pass means:** the defect is fixed. The test is then reported as a failure, as a reminder to remove its "expected to fail" mark.
- **Fail means:** two identical records are saved. This is the current, known result.
- **Limits:** See [BUG-ORANGEHRM-006](../bug-reports/BUG-ORANGEHRM-006-double-clicking-save-creates-duplicate-records.md).
- **Latest result:** all 4 cases were expected failures locally in Chromium (December 17, 2026), because of BUG-ORANGEHRM-006.

### A double-click adds one employee when there's an ID

`test_double_click_adds_one_employee_with_an_id` · TC-ERR-002 · REQ-18.1

- **Checks:** a double-click on Save adds one employee when an employee ID is filled in.
- **Why it matters:** duplicate people are hard to tell apart and tedious to clean up.
- **Pass means:** only one person was added.
- **Fail means:** one person is in the system twice.
- **Limits:** the test types its own ID instead of using the suggested one.
- **Latest result:** passed locally in Chromium (December 17, 2026).

### A double-click books leave once

`test_double_click_books_leave_once` · TC-ERR-003 · REQ-18.1

- **Checks:** a double-click on Apply books one request, and the second is caught as an overlap: a message pops up, or the form lists the overlapping request, depending on whether the first booking was saved before the second click's overlap check returned.
- **Why it matters:** a doubled request would use up leave twice.
- **Pass means:** the overlap check caught the second click.
- **Fail means:** one day off could cost two days.
- **Limits:** which of the two signs appears depends on timing. Until December 21, 2026 the test accepted only the message, and it failed once on the Python port when the form showed the list instead, with one booking.
- **Latest result:** passed locally in Chromium (December 21, 2026).

### Timesheet hours stay within a day

`test_timesheet_hours_limits` · TC-ERR-004 · REQ-18.2

- **Checks:** 23:59 is accepted. 24:00, 80, -8 and 8:75 show an error.
- **Why it matters:** 80 instead of 8 is an easy slip, and pay can depend on it.
- **Pass means:** the limits are right on both sides.
- **Fail means:** impossible hours can be entered, or possible ones are refused.
- **Limits:** it checks the message while typing, and doesn't save the timesheet.
- **Latest result:** all 5 cases passed locally in Chromium (December 17, 2026).

### Expense amounts stay within limits

`test_expense_amount_limits` · TC-ERR-005 · REQ-18.2

- **Checks:** 0, -5, 1.999 and 10,000,000,000 are refused with a message, and no expense is saved.
- **Why it matters:** a wrong amount is money paid out wrongly.
- **Pass means:** none of the four was saved.
- **Fail means:** an impossible amount reached the claim.
- **Limits:** zero is refused only after saving, with the unhelpful message "Invalid Parameter". Expenses can also be dated more than a year ahead. That was seen by hand and isn't covered by a test.
- **Latest result:** all 4 cases passed locally in Chromium (December 17, 2026).

### A birth date in the future is refused

`test_birth_date_in_the_future_is_refused` · TC-ERR-006 · REQ-18.2

- **Checks:** a birth date one year from today isn't saved.
- **Why it matters:** a mistyped year makes every calculation from the person's age wrong.
- **Pass means:** the defect is fixed. The test is then reported as a failure, as a reminder to remove its "expected to fail" mark.
- **Fail means:** the date is stored and success is reported. This is the current, known result.
- **Limits:** See [BUG-ORANGEHRM-010](../bug-reports/BUG-ORANGEHRM-010-future-birth-date-is-accepted.md).
- **Latest result:** expected failure locally in Chromium (December 17, 2026), because of BUG-ORANGEHRM-010.

### An entitlement over the limit is refused

`test_entitlement_over_the_limit_is_refused` · TC-ERR-007 · REQ-18.2

- **Checks:** 10,000 days of leave shows "Should be less than 10000".
- **Why it matters:** an extra zero would give someone years of leave.
- **Pass means:** the form points out the number.
- **Fail means:** any number of days can be granted.
- **Limits:** it checks the form's message and doesn't try to save. The limit is far above what anyone needs, so most slips would still be accepted.
- **Latest result:** passed locally in Chromium (December 17, 2026).

### An entitlement can't drop below the days used

`test_entitlement_cannot_drop_below_the_days_used` · TC-ERR-008 · REQ-18.2

- **Checks:** someone granted five days books four. Changing the five to two is refused, and five stay.
- **Why it matters:** the balance would become negative without anyone noticing.
- **Pass means:** days already used are protected.
- **Fail means:** a correction can put someone in debt.
- **Latest result:** passed locally in Chromium (December 17, 2026).

### Names from any language are kept

`test_names_from_any_language_are_kept` · TC-ERR-009 · REQ-18.3

- **Checks:** Zoë, O'Brien and 李 are the same after saving and reloading the page.
- **Why it matters:** a name that comes back changed is wrong on every document.
- **Pass means:** each name was stored exactly as typed.
- **Fail means:** some letters are lost or replaced.
- **Limits:** three samples, not every alphabet.
- **Latest result:** all 3 cases passed locally in Chromium (December 17, 2026).

### HTML in a name is shown as text

`test_html_in_a_name_is_shown_as_text` · TC-ERR-010 · REQ-18.3

- **Checks:** a first name with bold tags appears in the employee list with its tags visible, not in bold.
- **Why it matters:** if a name could add HTML to a page, it could also add harmful code.
- **Pass means:** the list treats the name as text.
- **Fail means:** text from one user can change what others see.
- **Limits:** one tag in one list. It isn't a full security test.
- **Latest result:** passed locally in Chromium (December 17, 2026).

### A name with an emoji is handled

`test_emoji_in_a_name_is_handled` · TC-ERR-011 · REQ-18.3

- **Checks:** a name with an emoji is saved or refused, without an unexpected error.
- **Why it matters:** phones make emoji easy to enter by accident, and the message should say what to fix.
- **Pass means:** the name was saved or clearly refused. This is the expected result on OrangeHRM-Python, which fixes the defect. On PHP OrangeHRM a pass means the defect is fixed there too, and the test is reported as a failure, as a reminder to remove its "expected to fail" mark.
- **Fail means:** the server fails with "Unexpected Error Occurred". This is the known result on PHP OrangeHRM. On OrangeHRM-Python it would mean the migration brought the defect back.
- **Limits:** See [BUG-ORANGEHRM-009](../bug-reports/BUG-ORANGEHRM-009-emoji-in-a-name-causes-a-server-error.md). The suite tells the two apps apart by the server's name (`target_app` in the root `conftest.py`, or `ORANGEHRM_APP`).
- **Latest result:** passed on OrangeHRM-Python and expected failure on PHP OrangeHRM 5.9.1, in Chromium (December 21, 2026).

### A space before a username is removed

`test_space_before_a_username_is_removed` · TC-ERR-012 · REQ-18.3

- **Checks:** an account is created with a space typed before the username. The person can sign in without it.
- **Why it matters:** copied text often brings a space along, and it can't be seen.
- **Pass means:** the space was removed.
- **Fail means:** the person can't sign in, and nothing shows why.
- **Latest result:** passed locally in Chromium (December 17, 2026).

### The leave balance is the limit

`test_leave_balance_is_the_limit` · TC-ERR-013 · REQ-18.4

- **Checks:** with two days left, three are refused, two are accepted, and then one more is refused.
- **Why it matters:** leave that was never earned has to be paid for or taken back.
- **Pass means:** the limit is exact: the last day can be used, but no more.
- **Fail means:** people can overbook, or can't use their last day.
- **Limits:** one person applying once at a time.
- **Latest result:** passed locally in Chromium (December 17, 2026).

### Weekends don't use leave

`test_weekends_do_not_use_leave` · TC-ERR-014 · REQ-18.4

- **Checks:** Friday to Monday is listed as two days.
- **Why it matters:** counting Saturday and Sunday would cost people leave they don't owe.
- **Pass means:** only working days were counted.
- **Fail means:** balances are wrong after any leave across a weekend.
- **Limits:** it uses the standard Monday to Friday work week.
- **Latest result:** passed locally in Chromium (December 17, 2026).

### Leave on a weekend only is refused

`test_weekend_only_leave_is_refused` · TC-ERR-015 · REQ-18.4

- **Checks:** Saturday to Sunday is refused with "No Working Days Selected".
- **Why it matters:** it usually means the wrong dates were chosen.
- **Pass means:** the mistake was pointed out.
- **Fail means:** empty requests reach the supervisor.
- **Latest result:** passed locally in Chromium (December 17, 2026).

### Holidays don't use leave

`test_holidays_do_not_use_leave` · TC-ERR-016 · REQ-18.4

- **Checks:** Tuesday to Thursday around a Wednesday holiday is listed as two days.
- **Why it matters:** nobody should use leave on a day the company is closed.
- **Pass means:** the holiday was left out of the count.
- **Fail means:** people lose a day for every holiday inside their leave.
- **Limits:** the holiday exists before the leave is booked. Adding one afterwards isn't checked.
- **Latest result:** passed locally in Chromium (December 17, 2026).

### Two half days make one day

`test_two_half_days_make_one_day` · TC-ERR-017 · REQ-18.4

- **Checks:** with one day left, a morning is accepted, the same morning is refused, the afternoon is accepted, and nothing is left for the next day.
- **Why it matters:** half days are easy to book twice.
- **Pass means:** the halves fit together and can't overlap.
- **Fail means:** half days are double-booked or miscounted.
- **Latest result:** passed locally in Chromium (December 17, 2026).

### Leave across the year end needs both years

`test_leave_across_the_year_end_needs_both_years` · TC-ERR-018 · REQ-18.4

- **Checks:** leave from December 28 to January 8 is refused with only this year's days, and accepted once next year's are added.
- **Why it matters:** the end of the year is when most people book time off.
- **Pass means:** each year's balance is checked.
- **Fail means:** leave is taken from a year that has none.
- **Latest result:** passed locally in Chromium (December 17, 2026).

### A half-filled form saves nothing

`test_half_filled_form_saves_nothing` · TC-ERR-019 · REQ-18.5

- **Checks:** a new employee is typed in but not saved. After refreshing, going back or cancelling, no such employee exists.
- **Why it matters:** an interrupted task shouldn't leave half a record.
- **Pass means:** nothing was saved.
- **Fail means:** incomplete people appear in the list.
- **Limits:** OrangeHRM closes the form without asking, so what was typed is lost.
- **Latest result:** all 3 cases passed locally in Chromium (December 17, 2026).

### Cancelled leave can't be approved from an old screen

`test_cancelled_leave_cannot_be_approved_from_an_old_screen` · TC-ERR-020 · REQ-18.6

- **Checks:** a supervisor has a request open when the employee cancels it. Approving it is refused, and it stays cancelled.
- **Why it matters:** otherwise someone would be marked as away while they're at work.
- **Pass means:** the server checked the request's current state.
- **Fail means:** an old screen can bring cancelled leave back.
- **Limits:** the message, "Performed action not allowed", doesn't say why.
- **Latest result:** passed locally in Chromium (December 17, 2026).

### Saving from an old screen keeps the other change

`test_saving_from_an_old_screen_keeps_the_other_change` · TC-ERR-021 · REQ-18.6

- **Checks:** an employee changes their middle name while an administrator has the same page open. The administrator then saves a license number. Both changes should be kept.
- **Why it matters:** two people often work on one record, and neither would know that something was lost.
- **Pass means:** the defect is fixed. The test is then reported as a failure, as a reminder to remove its "expected to fail" mark.
- **Fail means:** the employee's change is erased. This is the current, known result.
- **Limits:** See [BUG-ORANGEHRM-007](../bug-reports/BUG-ORANGEHRM-007-saving-from-an-old-screen-erases-another-change.md).
- **Latest result:** expected failure locally in Chromium (December 17, 2026), because of BUG-ORANGEHRM-007.

### A disabled account is signed out

`test_disabled_account_is_signed_out` · TC-ERR-022 · REQ-18.6

- **Checks:** an account is disabled while its owner is signed in. The next page they open is the sign-in page.
- **Why it matters:** someone who has left shouldn't be able to keep working.
- **Pass means:** access ended with the next page.
- **Fail means:** a disabled person can carry on until they sign out.
- **Limits:** it checks the next page they open, not the one already on screen.
- **Latest result:** passed locally in Chromium (December 17, 2026).

### Nobody can be their own supervisor

`test_nobody_can_be_their_own_supervisor` · TC-ERR-023 · REQ-18.7

- **Checks:** typing a person's own name as their supervisor finds no match.
- **Why it matters:** the person who checks the work should be someone else.
- **Pass means:** the form doesn't offer the choice.
- **Fail means:** people can supervise themselves.
- **Limits:** it checks the form. Tried by hand, the API did accept it, but then refused to let that person approve their own leave.
- **Latest result:** passed locally in Chromium (December 17, 2026).

### Two people can't supervise each other

`test_supervisors_cannot_form_a_circle` · TC-ERR-024 · REQ-18.7

- **Checks:** someone's direct report isn't offered as their supervisor, but an unrelated person is.
- **Why it matters:** a circle makes it unclear who approves what.
- **Pass means:** the form leaves out only the wrong people.
- **Fail means:** reporting lines can go in circles.
- **Limits:** two people in the form. Longer circles and the API aren't checked.
- **Latest result:** passed locally in Chromium (December 17, 2026).

### Administrators can't delete their own account

`test_own_account_cannot_be_deleted` · TC-ERR-025 · REQ-18.7

- **Checks:** an administrator who tries to delete their own account is refused, and can still sign in.
- **Why it matters:** the last administrator could lock everyone out.
- **Pass means:** the account was protected.
- **Fail means:** one wrong click removes your own access.
- **Latest result:** passed locally in Chromium (December 17, 2026).

### A deleted job title stays on the employee

`test_deleted_job_title_stays_on_the_employee` · TC-ERR-026 · REQ-18.7

- **Checks:** a job title is deleted while someone holds it. Their job page still shows it.
- **Why it matters:** deleting a list entry shouldn't rewrite people's records.
- **Pass means:** the employee's record was kept.
- **Fail means:** people lose their job title without warning.
- **Limits:** it doesn't check for a warning that the title is in use.
- **Latest result:** passed locally in Chromium (December 17, 2026).

### An import names the row that failed

`test_import_names_the_failing_row` · TC-ERR-027 · REQ-18.8

- **Checks:** in a file with one good and one bad row, the good one is imported and row 3 is named as failed.
- **Why it matters:** without the row number, a long file has to be checked by hand.
- **Pass means:** the person importing knows what to correct.
- **Fail means:** rows go missing without a trace.
- **Limits:** the bad row has no last name. Some other faults aren't reported, which is covered separately.
- **Latest result:** passed locally in Chromium (December 17, 2026).

### An import refuses the same person twice

`test_import_refuses_the_same_person_twice` · TC-ERR-028 · REQ-18.8

- **Checks:** when two rows have the same employee ID, one is imported and one is reported.
- **Why it matters:** files are often put together from several lists.
- **Pass means:** the repeated ID was caught.
- **Fail means:** duplicate people are created in bulk.
- **Limits:** it doesn't cover repeated rows without an ID.
- **Latest result:** passed locally in Chromium (December 17, 2026).

### An import refuses a missing column

`test_import_refuses_a_missing_column` · TC-ERR-029 · REQ-18.8

- **Checks:** a file without its last column is refused, and nobody is imported.
- **Why it matters:** every value after a missing column could end up in the wrong place.
- **Pass means:** the file's layout was checked first.
- **Fail means:** data could be imported into the wrong fields.
- **Limits:** it leaves out the last column only.
- **Latest result:** passed locally in Chromium (December 17, 2026).

### An import reports values it can't read

`test_import_reports_values_it_cannot_read` · TC-ERR-030 · REQ-18.8

- **Checks:** a birth date of 2026-13-45 and a gender of "Femail" should be reported.
- **Why it matters:** gaps that nobody is told about are found much later, if at all.
- **Pass means:** the defect is fixed. The test is then reported as a failure, as a reminder to remove its "expected to fail" mark.
- **Fail means:** the value is left blank and success is reported. This is the current, known result.
- **Limits:** See [BUG-ORANGEHRM-008](../bug-reports/BUG-ORANGEHRM-008-employee-import-drops-unreadable-values.md).
- **Latest result:** all 2 cases were expected failures locally in Chromium (December 17, 2026), because of BUG-ORANGEHRM-008.
