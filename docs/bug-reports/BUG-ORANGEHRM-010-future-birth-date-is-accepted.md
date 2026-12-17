# OrangeHRM Bug Report

## Defect ID

BUG-ORANGEHRM-010

## Title

A birth date in the future is accepted

## Reported By

Ray Graves

## Date Reported

2026-12-17

## Environment

- Application: OrangeHRM 5.9.1, local instance (`http://localhost:8080`)
- Browser: Chromium (Playwright)
- OS: Windows 11
- Test Build/Version: OrangeHRM 5.9.1 (local). Not checked on the public demo, because reproducing it creates data
- URL: `/web/index.php/pim/viewPersonalDetails/empNumber/{empNumber}`

## Related Requirement

REQ-18.2 (Typing Slips)

## Related Test Case

TC-ERR-006 (`test_birth_date_in_the_future_is_refused` in `tests/site/test_human_error.py`), a strict `xfail` test that asserts the correct behaviour.

## Severity

Low

## Priority

Low

## Preconditions

- Signed in as an Admin user, unless a step says otherwise, on a **local or test instance**. These steps create data, so don't run them on a shared one.
- An employee to test with.

## Steps to Reproduce

1. Open the employee's personal details.
2. Enter a **Date of Birth** one year from today.
3. Click **Save**.

## Expected Result

The form says the date can't be in the future.

## Actual Result

"Successfully Updated" is shown and the date is stored.

## Screenshot / Evidence

Captured on the local instance, 2026-12-17:

```text
PUT /api/v2/pim/employees/3039/personal-details  {"birthday":"2027-12-17", ...}
HTTP 200
Stored: birthday = 2027-12-17
```

## Status

New

## Notes

**Suspected cause (from reading the source, not confirmed by a code change):** the form (`EmployeePersonalDetails.vue`) and the API (`EmployeePersonalDetailAPI.php`) check only that the value is a date.

**Suggested fix:** refuse dates after today in both places.

**Impact:** a mistyped year goes unnoticed, and anything that uses the age will be wrong.
