# OrangeHRM Bug Report

## Defect ID

BUG-ORANGEHRM-009

## Title

An emoji in an employee's name causes a server error instead of a clear message

## Reported By

Ray Graves

## Date Reported

2026-12-17

## Environment

- Application: OrangeHRM 5.9.1, local instance (`http://localhost:8080`)
- Browser: Chromium (Playwright)
- OS: Windows 11
- Test Build/Version: OrangeHRM 5.9.1 (local). Not checked on the public demo, because reproducing it creates data
- URL: `/web/index.php/pim/addEmployee`

## Related Requirement

REQ-18.3 (Messy Text)

## Related Test Case

TC-ERR-011 (`test_emoji_in_a_name_is_handled` in `tests/site/test_human_error.py`), a strict `xfail` test that asserts the correct behaviour.

## Severity

Low

## Priority

Low

## Preconditions

- Signed in as an Admin user, unless a step says otherwise, on a **local or test instance**. These steps create data, so don't run them on a shared one.

## Steps to Reproduce

1. Go to PIM > Add Employee.
2. Enter a first name that contains an emoji, such as `Sam😀`, and a last name.
3. Click **Save**.

## Expected Result

The name is saved, or the form says which character isn't allowed.

## Actual Result

"Unexpected Error Occurred" is shown and nothing is saved. Searching the employee list for an emoji fails in the same way.

## Screenshot / Evidence

Captured on the local instance, 2026-12-17:

```text
POST /api/v2/pim/employees  {"firstName":"Slipe955b21😀", "lastName":"Mistake", ...}
HTTP 500  {"error":{"status":"500", "message":"Unexpected Error Occurred"}}

Searching the employee list for Sam😀:
GET /api/v2/pim/employees?nameOrId=Sam%F0%9F%98%80&includeEmployees=onlyCurrent
HTTP 500  {"error":{"status":"500", "message":"Unexpected Error Occurred"}}

orangehrm.log: 1366 Incorrect string value: '\xF0\x9F\x98\x80' for column `orangehrm_db`.`hs_hr_employee`.`emp_firstname`
```

## Status

New

## Notes

**Suspected cause (from reading the source, not confirmed by a code change):** the employee table was created with the `utf8` character set, which can't hold emoji, while the application connects with `utf8mb4`.

**Suggested fix:** convert the tables to `utf8mb4`, or check the text before saving.

**Impact:** the person sees a message that doesn't say what to correct. No data is lost, and accents and Chinese characters are saved correctly.

**OrangeHRM-Python (December 21, 2026):** the Python port doesn't have this defect: it saves the name with the emoji. Its test is therefore expected to fail only on PHP OrangeHRM, and must pass on the port (`php_defect` in `tests/site/test_human_error.py`).
