# Postman Collections

Four Postman collections, each one JSON file (Collection v2.1) under `postman/collections/`. Import them into Postman;
Local View does not open them in place.

* `OrangeHRM - Demo Smoke`: a short read-only run against the public demo, for Postman cloud ([details](#demo-smoke-for-postman-cloud)).
* `OrangeHRM - API Suite`: a short ordered run, from sign-in to teardown (next section).
* `OrangeHRM - User Stories`: scenario tests, one folder per user story.
* `OrangeHRM Open Source - REST API v2 docs`: the REST API v2 reference, 490 requests, one per operation in
  `postman/specs/orangehrm-v2.json` (checked 2026-12-15), each with an expected-result test. The sections from
  [What each request asserts](#what-each-request-asserts) onwards describe this collection.

Exhaustive role coverage lives in the pytest suite (`tests/api/`, see [run-options.md](run-options.md)).

| Target | Collections |
|--------|-------------|
| Local OrangeHRM, which the test suite is designed for | API Suite, User Stories, REST API v2 docs |
| Public demo, including Postman cloud | Demo Smoke only |

> **Local stack only, except Demo Smoke.** The other three collections contain `POST`, `PUT` and `DELETE` requests.
> Do not run them against the public demo or any instance whose data you need.

## API suite

`postman/collections/OrangeHRM - API Suite.postman_collection.json` has 46 requests in 7 folders. Run the whole
collection from top to bottom: each folder relies on the session left by the one before it.

| Folder | What it checks | Story |
|--------|----------------|-------|
| 01 Environment and Auth | Variables are set, anonymous calls are refused, `seed.admin` can sign in | US-API-001 |
| 02 Smoke | Four read-only lists return data | - |
| 03 Response Contract | Response structure, JSON header, paging and error format | US-API-002 |
| 04 Data Lifecycle | Create, read, update and delete one job title | US-API-004 |
| 05 Input Validation | Bad input is rejected | US-API-003 |
| 06 Role-Based Access | Supervisor and employee get 403 on admin endpoints | US-API-005 |
| 07 Runner and Teardown | Signing out closes the session | - |

**To run it,** follow the steps for the [user story collection](#user-story-collection), but import this file and run the
whole collection.

**Expect every check to pass.** Two known OrangeHRM defects aren't checked here. The pytest suite covers them as expected
failures: [BUG-ORANGEHRM-001](../bug-reports/BUG-ORANGEHRM-001-nonexistent-employee-returns-422-instead-of-404.md)
(TC-API-025) and [BUG-ORANGEHRM-002](../bug-reports/BUG-ORANGEHRM-002-malformed-json-body-silently-treated-as-empty.md)
(TC-API-024).

To run it from a terminal, use the [Postman CLI](https://learning.postman.com/docs/postman-cli/postman-cli-overview/)
(`npm install -g postman-cli`). No Postman account is needed:

```powershell
postman collection run "postman/collections/OrangeHRM - API Suite.postman_collection.json" `
  -e "postman/environments/OrangeHRM Local.postman_environment.json" `
  --env-var "seedPassword=$env:SEED_USER_PASSWORD" --no-report-events
```

Set `SEED_USER_PASSWORD` in that window first, to the password the seed script used. `--no-report-events` stops the CLI
from sending run results to Postman's API Catalog, which it does by default.

**Verified 2026-12-16** against the local stack with Postman CLI 1.102.0: 46 requests, 97 checks, 0 failed.

Earlier the same day, the suite ran in the Postman app against OrangeHRM 5.9.1 with an extra check for each known defect:
the other 97 checks passed and those two failed, so the two were removed. In a small stand-in runner, a wrong password
made the suite fail, and pointed at the public demo it sent no requests. **Not verified:** Newman, and the shortened suite
in the Postman app.

## Demo smoke, for Postman cloud

`postman/collections/OrangeHRM - Demo Smoke.postman_collection.json` has 19 requests in 5 folders. Postman's cloud can't
reach an OrangeHRM on your own computer, so cloud runs and monitors use the public demo.

| Folder | What it checks |
|--------|----------------|
| 01 Access and Sign-in | Anonymous calls are refused, Admin can sign in |
| 02 Main Lists | Six lists from five modules load |
| 03 Response Structure | Envelope, paging limit, expected fields, no password in user records |
| 04 Input Validation | Bad parameters and unknown routes are rejected |
| 05 Sign Out | Signing out closes the session |

**It only reads.** The one `POST` is the sign-in form. A collection script refuses any other host and any other request
that isn't a `GET`.

**To run it in Postman cloud**

1. In Postman, **Import** the collection file and `postman/environments/OrangeHRM Demo.postman_environment.json`.
2. Run the whole collection with the `OrangeHRM Demo` environment to check the import.
3. Create a monitor or scheduled run for the collection, using the same environment.

The environment file holds the demo's published login (`Admin` / `admin123`). Never put a local or private password in it.

To run it from a terminal:

```powershell
postman collection run "postman/collections/OrangeHRM - Demo Smoke.postman_collection.json" `
  -e "postman/environments/OrangeHRM Demo.postman_environment.json" --no-report-events
```

**When it fails,** check the demo first. Anyone can change its data, settings or Admin password, and it can be slow or
offline. If sign-in fails, the run stops there. Responses can include names that other visitors typed in, so check a run's
results before sharing them.

**Verified 2026-12-16** against the public demo with Postman CLI 1.102.0: 19 requests, 42 checks, 0 failed. It sent no
requests when pointed at `localhost`, blocked a test `DELETE`, and stopped at sign-in with a wrong password.
**Not verified:** the Postman app, a monitor or a scheduled cloud run.

## User story collection

`postman/collections/OrangeHRM - User Stories.postman_collection.json` has one folder per API-testable user story, named like the stories in
`jira/` (for example `US-LEAVE-004 Approve Leave Request`): 28 folders, 180 requests. UI-only stories have no folder:
`US-DASH-002` (menu), `US-UI-001` (layout) and `US-UI-002` (buttons and links).

**To run it**

1. Start the local stack and run `python scripts/seed_local_data.py`.
2. In Postman, **Import** that collection file and `postman/environments/OrangeHRM Local.postman_environment.json`.
3. In the imported environment, set the **current value** of `seedPassword`. Do not save a value into the file.
4. Run one folder, or the whole collection, with the Collection Runner. Keep the request order inside a folder.

Each folder signs in through the normal login form as the person in the story (read the CSRF token, post the form,
keep the session cookie), so it needs no OAuth token and can switch between employee and supervisor. Folders that
create or change data clean it up at the end. A collection script refuses any host other than localhost. If a run stops
half-way, the clean-up requests at the end of that folder have not run, so check for leftovers.

To run the whole collection from a terminal, use the Postman CLI, with `SEED_USER_PASSWORD` set as for the
[API suite](#api-suite):

```powershell
postman collection run "postman/collections/OrangeHRM - User Stories.postman_collection.json" `
  -e "postman/environments/OrangeHRM Local.postman_environment.json" `
  --env-var "seedPassword=$env:SEED_USER_PASSWORD" --no-report-events
```

**Verified 2026-12-16** against the local stack with Postman CLI 1.102.0: 28 folders, 180 requests, 340 checks, 0 failed.

Before that, a small stand-in runner (one cookie jar, `pm.test` scripts run in Node) gave the same totals, and each folder
also passed on its own. Removing the approval step or using a wrong password made it fail, and pointing it at the public
demo sent no requests. **Not verified:** the Postman app's import and Collection Runner.

## What each request asserts

The tests were built from the saved example responses in the collection:

* the status matches the documented success response (200);
* the response is JSON;
* the documented top-level keys are present;
* `data`, where documented, is the expected type (object, array, ...).

They check shape, not values. There are no error-case tests (401, 403, 404, 422).

For 12 endpoints the documented example differs from the real OrangeHRM 5.9.1 response. Their tests follow the real
response and start with a `// NOTE:` comment: `admin/localization`, `admin/modules`,
`dashboard/config/employee-on-leave-today`, `dashboard/employees/action-summary`, `leave/leave-periods`,
`leave/leave-types`, `leave/reports`, `pim/optional-field`, `pim/reporting-methods`, `pim/termination-reasons`,
`recruitment/hiring-managers` and `time/customers`.

## Environment and sign-in

`postman/environments/OrangeHRM Local.postman_environment.json` holds these variables (plus `seedPassword` for the user
story collection):

| Variable | Meaning |
|----------|---------|
| `baseUrl` | `http://localhost:8080/web/index.php`. Requests are built as `{{baseUrl}}/api/v2/...` |
| `clientId` | OAuth 2.0 client id of the **public** client (Authorization Code + PKCE, no secret) |

`clientId` is an identifier, not a secret. `python scripts/seed_local_data.py` creates the client if it is missing and
logs the id on every run:

```text
INFO OAuth clientId for Postman: <32-hex-id>  (redirect URI https://oauth.pstmn.io/v1/callback)
```

The id differs per install, so set yours in the imported environment.

**The collection's OAuth 2.0 settings do not include a client id.** Before asking for a token, open the collection's
**Authorization** tab and set:

| Field | Value |
|-------|-------|
| Grant type | Authorization Code (with PKCE) |
| Client ID | `{{clientId}}` |
| Client secret | leave empty |
| Callback URL | `https://oauth.pstmn.io/v1/callback` |

Then choose **Get New Access Token** and sign in. OrangeHRM offers only the authorization-code and refresh-token
grants, so the first token always needs a browser sign-in.

## Running requests

1. Start the local stack and run `python scripts/seed_local_data.py` once.
2. In Postman, **Import** the collection file and the environment file, then select the `OrangeHRM Local` environment.
3. Set up sign-in as above.
4. Replace the placeholders in the request (`:id` path segments, literal `"string"` values) with real data, then send it.

364 of the 490 requests contain such placeholders, so the collection cannot yet run unattended.

## Response behaviour to allow for

Observed on the local 5.9.1 instance:

| Behaviour | Detail |
|-----------|--------|
| `meta` changes type | `[]` when empty, an object otherwise |
| `error.status` changes type | a number on 401, a string on 400, 404, 422, 500 and 501 |
| Non-JSON 404 | unknown routes and non-numeric ids return an empty `text/html` body |
| 401 message | no `Authorization` header gives `Session expired`; an invalid one gives a different message |

## Verification status

* All 490 test scripts compile. The JSON file was converted from git-native v3 YAML; every request, script, saved
  example and folder was compared with the YAML source with no differences.
* Of the 106 `GET` requests with no path id, 60 returned 200 against the local seeded stack: 48 matched the documented
  shape and 12 did not (listed above). The other 46 returned errors with their placeholder values.
* **Not verified:** everything else was not sent, and nothing has been run in the Postman app or Collection Runner.
  The JSON has not been imported into Postman.
