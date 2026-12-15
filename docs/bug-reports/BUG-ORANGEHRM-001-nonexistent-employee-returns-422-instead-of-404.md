# OrangeHRM Bug Report

## Defect ID

BUG-ORANGEHRM-001

## Title

REST API returns HTTP 422 "Invalid Parameter" instead of 404 "Record Not Found" when an employee does not exist

## Reported By

Ray Graves

## Date Reported

2026-12-15

## Environment

- Application: OrangeHRM 5.9.1, local instance (`http://localhost:8080`); also reproduced on the public demo (`https://opensource-demo.orangehrmlive.com`)
- Browser: none required (API defect). Reproduced with the browser DevTools console (`fetch`) and with Playwright `APIRequestContext` (`tests/api/`)
- OS: Windows 11
- Test Build/Version: OrangeHRM 5.9.1 (local); API spec version 2.8.1 (`postman/specs/orangehrm-v2.json`); demo version not published
- URL: `/web/index.php/api/v2/pim/employees/{empNumber}/personal-details`

## Related Requirement

REQ-11.3 (API Input Validation)

## Related Test Case

TC-API-009 (case id `nonexistent-employee`, `tests/api/test_api_validation.py`). That test currently asserts the 422, so it documents the behaviour described here rather than the expected one.

## Severity

Low

## Priority

Low

## Preconditions

- Logged in to OrangeHRM as an Admin user (the session cookie is what authenticates the API calls).
- No employee with `empNumber` 999999 exists (true on both the local instance and the demo).

## Steps to Reproduce

1. Log in to OrangeHRM in the browser and open any page of the application.
2. Open the browser DevTools console.
3. Request a nonexistent employee:

   ```js
   await fetch('/web/index.php/api/v2/pim/employees/999999/personal-details')
     .then(async r => [r.status, await r.text()])
   ```

4. Repeat for the other employee sub-resources and for the update call:

   ```js
   await fetch('/web/index.php/api/v2/pim/employees/999999/job-details').then(r => r.status)
   await fetch('/web/index.php/api/v2/pim/employees/0/personal-details').then(r => r.status)
   await fetch('/web/index.php/api/v2/pim/employees/999999/personal-details', {
     method: 'PUT', headers: {'content-type': 'application/json'},
     body: JSON.stringify({firstName: 'A', lastName: 'B'})
   }).then(r => r.status)
   ```

5. For comparison, request a nonexistent id on a sibling endpoint:

   ```js
   await fetch('/web/index.php/api/v2/admin/job-titles/999999')
     .then(async r => [r.status, await r.text()])
   ```

## Expected Result

A request for an employee that does not exist returns **HTTP 404** with the standard body used elsewhere in the API:

```json
{"error":{"status":"404","message":"Record Not Found"}}
```

This is what the project's own API spec documents for `GET` and `PUT` `/api/v2/pim/employees/{empNumber}/personal-details` (`404`, `RecordNotFound`), and what every other endpoint checked returns.

## Actual Result

Every employee endpoint checked returns **HTTP 422** and blames the `empNumber` parameter as if it were malformed:

```json
{"error":{"status":"422","message":"Invalid Parameter","data":{"invalidParamKeys":["empNumber"]}}}
```

| Request (nonexistent id) | Status |
|---|---|
| `GET pim/employees/999999/personal-details` | 422 |
| `PUT pim/employees/999999/personal-details` | 422 |
| `GET pim/employees/999999/job-details` | 422 |
| `GET pim/employees/0/personal-details` | 422 |

Sibling endpoints in the same situation behave as documented (`404`, `{"error":{"status":"404","message":"Record Not Found"}}`):

| Request (nonexistent id) | Status |
|---|---|
| `GET admin/job-titles/999999` | 404 |
| `GET admin/locations/999999` | 404 |
| `GET leave/leave-types/999999` | 404 |
| `GET time/customers/999999` | 404 |
| `GET admin/users/999999` | 404 |
| `GET recruitment/vacancies/999999` | 404 |

Related inconsistency: a **non-numeric** id (`GET pim/employees/abc/personal-details`) returns **404 with an empty body**, not the JSON error envelope the rest of the API uses.

Reproduced on both targets:

| Target | `GET pim/employees/999999/personal-details` | `GET admin/job-titles/999999` |
|---|---|---|
| Local 5.9.1 | 422 | 404 |
| Public demo | 422 | 404 |

## Screenshot / Evidence

No screenshot: this is an API defect. Captured responses (local instance, 2026-12-15):

```text
GET /web/index.php/api/v2/pim/employees/999999/personal-details
HTTP 422  content-type: application/json
{"error":{"status":"422","message":"Invalid Parameter","data":{"invalidParamKeys":["empNumber"]}}}

GET /web/index.php/api/v2/admin/job-titles/999999
HTTP 404
{"error":{"status":"404","message":"Record Not Found"}}
```

Automated reference: `tests/api/test_api_validation.py`, case `nonexistent-employee`.

## Status

New

## Notes

**This may be deliberate.** For a restricted user (seeded `seed.ess1`), requesting an employee that exists but is not accessible to them (`SEED0014`) and requesting one that does not exist give the **identical** 422 response. That is consistent with an anti-enumeration design: the API does not reveal which employee ids exist. If that is the intent, the behaviour is still a defect for two reasons:

- It is undocumented, and it contradicts the published spec, which promises 404.
- The message "Invalid Parameter" is misleading. The id is well-formed; it is the record that is missing or off-limits. It also applies to Admin users, who can see every employee, so there is nothing to protect in their case.

**Suspected cause (from reading the source, not confirmed by a code change):** `empNumber` is validated with `Rules::IN_ACCESSIBLE_EMP_NUMBERS`. In `orangehrm-app/src/plugins/orangehrmCorePlugin/Api/V2/Validator/Rules/InAccessibleEmpNumbers.php`, `validate()` returns false both when the employee does not exist and when the caller may not access them, and the framework reports a failed validation rule as 422. An authorization/existence decision is therefore surfaced as an input-validation error.

**Suggested fix (either):**
1. Return 404 `Record Not Found` for both "missing" and "not accessible". This keeps the non-enumeration property and matches the spec and the sibling endpoints.
2. Keep 422, but document it in the OpenAPI spec and give it a clearer message.

**Impact:** low. A client cannot tell "this employee was deleted" from "I sent a bad id", so generic error handling that keys off 404 will not work for employee endpoints. No data is exposed or changed.

**Not yet automated as an expected-failure test.** TC-API-009 currently passes because it asserts the current 422.
