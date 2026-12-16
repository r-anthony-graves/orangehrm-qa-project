# Postman Collections

Two Postman collections, each one JSON file (Collection v2.1) under `postman/collections/`. Import them into Postman;
Local View does not open them in place.

* `OrangeHRM - User Stories`: scenario tests, one folder per user story (next section).
* `OrangeHRM Open Source - REST API v2 docs`: the REST API v2 reference, 490 requests, one per operation in
  `postman/specs/orangehrm-v2.json` (checked 2026-12-15), each with an expected-result test. The sections after the next
  one describe this collection.

Exhaustive role coverage lives in the pytest suite (`tests/api/`, see [run-options.md](run-options.md)).

> **Local stack only.** Both collections contain `POST`, `PUT` and `DELETE` requests. Do not run them
> against the public demo or any instance whose data you need.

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

**Verified:** every request was run against the local stack by a small stand-in runner that sends the requests in order
with one cookie jar and executes the `pm.test` scripts in Node: 340 assertions, 0 failed; each folder also passed on its
own. Removing the approval step or using a wrong password made it fail, and pointing it at the public demo sent no
requests. **Not verified:** the Postman app's import and Collection Runner.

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
