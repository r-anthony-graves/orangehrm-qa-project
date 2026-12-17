# OrangeHRM Bug Report

## Defect ID

BUG-ORANGEHRM-007

## Title

Saving personal details from a screen opened earlier erases another person's change without a warning

## Reported By

Ray Graves

## Date Reported

2026-12-17

## Environment

- Application: OrangeHRM 5.9.1, local instance (`http://localhost:8080`)
- Browser: Chromium (Playwright)
- OS: Windows 11
- Test Build/Version: OrangeHRM 5.9.1 (local). Not checked on the public demo, because reproducing it creates data
- URL: `/web/index.php/pim/viewPersonalDetails/empNumber/{empNumber}` and `/pim/viewMyDetails`

## Related Requirement

REQ-18.6 (Working From an Old Screen)

## Related Test Case

TC-ERR-021 (`test_saving_from_an_old_screen_keeps_the_other_change` in `tests/site/test_human_error.py`), a strict `xfail` test that asserts the correct behaviour.

## Severity

High

## Priority

High

## Preconditions

- Signed in as an Admin user, unless a step says otherwise, on a **local or test instance**. These steps create data, so don't run them on a shared one.
- An employee has a login.
- An administrator and the employee are signed in, in separate browsers.

## Steps to Reproduce

1. The administrator opens the employee's personal details and leaves the page open.
2. The employee opens **My Info**, enters a middle name and saves.
3. The administrator, still on the old page, enters a driver's license number and saves.

## Expected Result

Both changes are kept, or the administrator is told that the record has changed.

## Actual Result

Both saves report success, but the middle name is now blank. Nobody is told.

## Screenshot / Evidence

Captured on the local instance, 2026-12-17:

```text
Employee:       PUT /api/v2/pim/employees/3531/personal-details  {"middleName":"Newname", "drivingLicenseNo":"", ...}
HTTP 200  {"data":{"middleName":"Newname", ...}}
Administrator:  PUT /api/v2/pim/employees/3531/personal-details  {"middleName":"", "drivingLicenseNo":"X123", ...}
HTTP 200  {"data":{"middleName":"", "drivingLicenseNo":"X123", ...}}
```

## Status

New

## Notes

**Suspected cause (from reading the source, not confirmed by a code change):** `EmployeePersonalDetails.vue` sends every field on the form, not only the changed ones, and nothing in the request says which version of the record it was based on.

**Suggested fix:** send only the changed fields, or send the version that was read and refuse the save if the record has changed since.

**Impact:** any field on the page can be silently put back to an old value, and neither person has a reason to check. Other forms that send the whole record may behave the same way, but only this one was tested.
