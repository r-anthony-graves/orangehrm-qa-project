# OrangeHRM Bug Report

## Defect ID

BUG-ORANGEHRM-008

## Title

Importing employees drops birth dates and genders it can't read, and still reports success

## Reported By

Ray Graves

## Date Reported

2026-12-17

## Environment

- Application: OrangeHRM 5.9.1, local instance (`http://localhost:8080`)
- Browser: Chromium (Playwright)
- OS: Windows 11
- Test Build/Version: OrangeHRM 5.9.1 (local). Not checked on the public demo, because reproducing it creates data
- URL: `/web/index.php/pim/pimCsvImport`

## Related Requirement

REQ-18.8 (Choosing the Wrong File)

## Related Test Case

TC-ERR-030 (`test_import_reports_values_it_cannot_read` in `tests/site/test_human_error.py`), a strict `xfail` test that asserts the correct behaviour.

## Severity

Medium

## Priority

Medium

## Preconditions

- Signed in as an Admin user, unless a step says otherwise, on a **local or test instance**. These steps create data, so don't run them on a shared one.
- OrangeHRM's sample CSV file, from the import page.

## Steps to Reproduce

1. Fill in one row of the sample file with a first and last name.
2. Enter `2026-13-45` as date_of_birth, or `Femail` as gender.
3. Import the file.
4. Open the new employee's personal details.

## Expected Result

The import reports the row, as it does when the last name is missing. Naming the value as well would help.

## Actual Result

The import says "1 Record Successfully Imported". The birth date or gender is blank.

## Screenshot / Evidence

Captured on the local instance, 2026-12-17:

```text
File: date_of_birth = 2026-13-45, gender = Femail
POST /api/v2/pim/csv-import
HTTP 200  {"meta":{"total":1, "success":1, "failed":0, "failedRows":[]}}
Screen: 1 Record Successfully Imported
Stored: birthday = null, gender = null
```

## Status

New

## Notes

**Suspected cause (from reading the source, not confirmed by a code change):** `PimCsvDataImport.php` turns a date it can't read into an empty one (`getDateTimeIfValid`) and ignores any gender other than male or female. Neither is logged or reported.

**Suggested fix:** report the row as failed, or import it and list the values that were left out.

**Impact:** the person importing has no reason to look for gaps. The same code handles marital status, nationality and other columns in this way, but only birth date and gender were tested.
