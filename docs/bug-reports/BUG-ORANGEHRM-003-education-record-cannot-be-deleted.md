# OrangeHRM Bug Report

## Defect ID

BUG-ORANGEHRM-003

## Title

An education record can't be deleted from an employee's profile; the request fails with "Records Not Found"

## Reported By

Ray Graves

## Date Reported

2026-12-16

## Environment

- Application: OrangeHRM 5.9.1, local instance (`http://localhost:8080`)
- Browser: Chromium (Playwright)
- OS: Windows 11
- Test Build/Version: OrangeHRM 5.9.1 (local). Not checked on the public demo, because reproducing it creates data
- URL: `/web/index.php/pim/viewQualifications/empNumber/{empNumber}`

## Related Requirement

REQ-3.5 (Employee Profile Records)

## Related Test Case

TC-SITE-019 (`test_education_can_be_deleted` in `tests/site/test_employee_profile.py`), a strict `xfail` test that asserts the correct behaviour.

## Severity

Medium

## Priority

Medium

## Preconditions

- Signed in as an Admin user on a **local or test instance**. These steps create data, so don't run them on a shared one.
- An education level exists (Admin > Qualifications > Education), and so does an employee to test with.

## Steps to Reproduce

1. Open the employee's profile and go to **Qualifications**.
2. Under **Education**, add a record with any level and save it.
3. Click the trash icon on that record and confirm with **Yes, Delete**.
4. Reload the page.

## Expected Result

The record is deleted and "Successfully Deleted" is shown.

## Actual Result

An error message says "Records Not Found", and the API answers HTTP 404. The record wasn't deleted.

## Screenshot / Evidence

Captured on the local instance, 2026-12-16:

```text
POST   /api/v2/pim/employees/159/educations  {"educationId":14, ...}
HTTP 200  {"data":{"id":5, ...}}

DELETE /api/v2/pim/employees/159/educations  {"ids":[5]}
HTTP 404  {"error":{"status":"404","message":"Records Not Found"}}
```

## Status

New

## Notes

**Suspected cause (from reading the source, not confirmed by a code change):** before deleting, `getExistingEmpEducationIdsByEmpNumber()` in `orangehrmPimPlugin/Dao/EmployeeEducationDao.php` (line 68) checks which records exist, but compares the record IDs with the **employee** column (`employeeEducation.employee`) instead of the record's own `employeeEducation.id`. It therefore finds nothing, unless one of the record IDs happens to equal the employee's number.

**Suggested fix:** compare the IDs with `employeeEducation.id`, as `deleteEmployeeEducations()` in the same file already does.

**Impact:** incorrect or outdated education data can't be removed from a profile. The problem can also seem to come and go, because the deletion works when the two numbers happen to match.
