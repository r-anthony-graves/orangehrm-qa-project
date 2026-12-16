# OrangeHRM Bug Report

## Defect ID

BUG-ORANGEHRM-005

## Title

An organization unit saved without a Unit Id or description can't be edited; the change is refused with "Invalid Parameter"

## Reported By

Ray Graves

## Date Reported

2026-12-16

## Environment

- Application: OrangeHRM 5.9.1, local instance (`http://localhost:8080`)
- Browser: Chromium (Playwright)
- OS: Windows 11
- Test Build/Version: OrangeHRM 5.9.1 (local). Not checked on the public demo, because reproducing it creates data
- URL: `/web/index.php/admin/viewCompanyStructure`

## Related Requirement

REQ-4.6 (Organization and System Settings)

## Related Test Case

TC-SITE-045 (`test_organization_unit_with_only_a_name_can_be_edited` in `tests/site/test_admin_settings.py`), a strict `xfail` test that asserts the correct behaviour.

## Severity

Medium

## Priority

Medium

## Preconditions

- Signed in as an Admin user on a **local or test instance**. These steps create data, so don't run them on a shared one.

## Steps to Reproduce

1. Go to **Admin > Organization > Structure** and switch on **Edit**.
2. Click **Add**, enter only a **Name**, and save. It saves without a problem.
3. Click the pencil icon on the new unit.
4. Change the name and click **Save**.

## Expected Result

The unit is renamed. Unit Id and Description are optional, so they can stay blank.

## Actual Result

A message says "Error: Invalid Parameter" without naming a field. The dialog stays open and the name doesn't change.

## Screenshot / Evidence

Captured on the local instance, 2026-12-16:

```text
PUT /api/v2/admin/subunits/9  {"unitId":null,"name":"Unit 0000aaa edited","description":null}
HTTP 422  {"error":{"status":"422","message":"Invalid Parameter","data":{"invalidParamKeys":["unitId","description"]}}}
```

## Status

New

## Notes

**Suspected cause (from reading the source, not confirmed by a code change):** blank values are stored as `null`, and the edit form sends that `null` back. In `orangehrmAdminPlugin/Api/SubunitAPI.php`, `getCommonBodyValidationRules()` requires text for both fields and doesn't accept `null`.

**Suggested fix:** accept `null` for both optional fields in the API, or send an empty string from the form.

**Impact:** units created with only a name can't be renamed until someone guesses that both optional fields must be filled in.
