# OrangeHRM Bug Report

## Defect ID

BUG-ORANGEHRM-002

## Title

REST API silently treats a malformed JSON request body as empty; an update with a truncated body returns 200 and wipes the employee's job details

## Reported By

Ray Graves

## Date Reported

2026-12-15

## Environment

- Application: OrangeHRM 5.9.1, local instance (`http://localhost:8080`), local test database only
- Browser: none required (API defect). Reproduced with Playwright `APIRequestContext`; the steps below use the browser DevTools console (`fetch`)
- OS: Windows 11
- Test Build/Version: OrangeHRM 5.9.1 (local); API spec version 2.8.1 (`postman/specs/orangehrm-v2.json`)
- URL: `/web/index.php/api/v2/pim/employees` and `/web/index.php/api/v2/pim/employees/{empNumber}/job-details`

## Related Requirement

REQ-11.3 (API Input Validation)

## Related Test Case

TC-API-024 (`test_malformed_json_body_is_rejected_and_changes_nothing` in `tests/api/test_api_validation.py`), a strict `xfail` test asserting the expected 400 and unchanged data. TC-API-011 covers the related case of well-formed JSON with bad values.

## Severity

High

## Priority

Medium

## Preconditions

- Logged in to OrangeHRM as an Admin user, on a **local/test instance** (Step 5 changes data; do not run it on a shared or public instance).
- For Step 5, an employee exists whose job details are filled in. Note its `empNumber` (used as `<empNumber>` below).

## Steps to Reproduce

1. Log in to OrangeHRM in the browser and open any page of the application.
2. Open the browser DevTools console.
3. Send several request bodies that are **not valid JSON** to the create-employee endpoint. Validation fails first, so nothing is created:

   ```js
   const bodies = ['{"firstName": "Api", ', '{not json', 'hello', '{}', '[]'];
   for (const body of bodies) {
     const r = await fetch('/web/index.php/api/v2/pim/employees', {
       method: 'POST', headers: {'content-type': 'application/json'}, body });
     console.log(JSON.stringify(body), r.status, await r.text());
   }
   ```

4. Control: send well-formed JSON that is only missing `lastName`:

   ```js
   await fetch('/web/index.php/api/v2/pim/employees', {
     method: 'POST', headers: {'content-type': 'application/json'},
     body: JSON.stringify({firstName: 'Api'}) }).then(async r => [r.status, await r.text()])
   ```

5. **Impact check (changes data, local instance only).** Note the employee's job details (PIM > employee > Job), then send an update whose body is cut off mid-JSON:

   ```js
   await fetch('/web/index.php/api/v2/pim/employees/<empNumber>/job-details', {
     method: 'PUT', headers: {'content-type': 'application/json'},
     body: '{"jobTitleId": 4, "empStatusId": ' }).then(r => r.status)
   ```

6. Reload the employee's Job page, or `GET .../job-details`, and compare with the values noted before.

## Expected Result

A body that cannot be parsed as JSON is rejected **before any endpoint logic runs**, with **HTTP 400 Bad Request** and a message that names the real problem (for example "Invalid JSON body"). The project's own spec documents `400 Bad Request` for `POST /api/v2/pim/employees`. No data is created or changed.

## Actual Result

**Steps 3-4:** all five unparseable or non-object bodies are indistinguishable from an empty body and return the same 422, which blames the *fields*, not the body:

| Body sent (`Content-Type: application/json`) | Status | `invalidParamKeys` |
|---|---|---|
| `{"firstName": "Api", ` (truncated) | 422 | `["firstName","lastName"]` |
| `{not json` | 422 | `["firstName","lastName"]` |
| `hello` | 422 | `["firstName","lastName"]` |
| `{}` | 422 | `["firstName","lastName"]` |
| `[]` | 422 | `["firstName","lastName"]` |
| Control: `{"firstName":"Api"}` (valid JSON) | 422 | `["lastName"]` (correct: `firstName` was read) |

The truncated body contains a valid `firstName`, yet the response says `firstName` is missing, so the client is told something false.

It is systemic, not specific to employees: `POST /api/v2/admin/job-titles` with `{not json` returns 422 `["title"]`.

**Step 5 (impact):** on an endpoint where every field is optional, the silently-empty body is applied as a real update:

- `PUT /api/v2/pim/employees/20/job-details` (seeded employee SEED0019, Lucas Almeida) with the truncated body returned **HTTP 200**.
- **All job fields were cleared.**

| Field | Before | After |
|---|---|---|
| Joined date | 2023-01-09 | null |
| Job title | QA Engineer | null |
| Employment status | Full-Time Contract | null |
| Department | Quality Assurance | null |
| Location | New York HQ | null |

A client that sends a cut-off or corrupted body (network truncation, a serialization bug, a proxy) gets **success and silent data loss**.

## Screenshot / Evidence

No screenshot: this is an API defect. Captured output (local instance, 2026-12-15):

```text
--- truncated JSON    '{"firstName": "Api", '
    HTTP 422  {"error":{"status":"422","message":"Invalid Parameter","data":{"invalidParamKeys":["firstName","lastName"]}}}
--- garbage           '{not json'
    HTTP 422  {"error":{"status":"422","message":"Invalid Parameter","data":{"invalidParamKeys":["firstName","lastName"]}}}
--- not JSON at all   'hello'
    HTTP 422  {"error":{"status":"422","message":"Invalid Parameter","data":{"invalidParamKeys":["firstName","lastName"]}}}
--- valid JSON, empty object '{}'
    HTTP 422  {"error":{"status":"422","message":"Invalid Parameter","data":{"invalidParamKeys":["firstName","lastName"]}}}
--- valid JSON array '[]'
    HTTP 422  {"error":{"status":"422","message":"Invalid Parameter","data":{"invalidParamKeys":["firstName","lastName"]}}}
--- control: valid JSON with firstName only
    HTTP 422  {"error":{"status":"422","message":"Invalid Parameter","data":{"invalidParamKeys":["lastName"]}}}
--- sibling: POST admin/job-titles '{not json'
    HTTP 422  {"error":{"status":"422","message":"Invalid Parameter","data":{"invalidParamKeys":["title"]}}}

employee count before/after: 20/20          (no employee was created by the rejected requests)

BEFORE: {'joinedDate': '2023-01-09', 'title': 'QA Engineer', 'status': 'Full-Time Contract', 'dept': 'Quality Assurance', 'location': 'New York HQ'}
PUT /api/v2/pim/employees/20/job-details  (truncated JSON) -> HTTP 200
AFTER:  {'joinedDate': None, 'title': None, 'status': None, 'dept': None, 'location': None}
```

## Status

New

## Notes

**Data restored.** The test employee's job details were restored by re-running `python scripts/seed_local_data.py`, and the restored values matched the "before" row. The data-changing step was **not** run against the public demo, so the impact is confirmed on the local instance only. The 422 behaviour in Steps 3-4 is the same kind of read-only/validation-only call as the other API tests and does not change data.

**Root cause (from reading the source):** in `orangehrm-app/src/plugins/orangehrmCorePlugin/Subscriber/RequestBodySubscriber.php`, `onRequestEvent()` (about lines 45-52) calls `json_decode($request->getContent(), true)` and only merges the result when `is_array($data)`. On invalid JSON `json_decode` returns `null`, the `is_array` check is false, and the body is dropped with **no error raised**. Every endpoint then sees an empty request.

**Suggested fix:** in that subscriber, when the content type is JSON and the body is non-empty but `json_last_error() !== JSON_ERROR_NONE` (or the decoded value is not an object/array), return **400 Bad Request** ("Invalid JSON body") before any endpoint logic runs. Fixing it in the one subscriber covers every endpoint.

**Why severity is High but priority Medium:** the failure needs a client to send a broken body, which is a client-side fault, so it is not triggered by normal UI use. But the server's response to that fault is to report success and destroy data, and it affects every write endpoint whose fields are optional. Priority can be raised if other optional-field `PUT` endpoints show the same wipe.

**Automated as a strict expected-failure test:** TC-API-024. It runs only against a local instance: it creates a throwaway employee with job details, sends a malformed body to `.../job-details`, and asserts **400** and **unchanged data**. It fails as expected while the defect is open (last confirmed December 16, 2026). Once the defect is fixed, the suite reports an unexpected pass as a failure, which is the cue to remove the `xfail` marker.
