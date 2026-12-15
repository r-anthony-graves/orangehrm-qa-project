# Postman Collection

One Postman collection, stored as git-native v3 YAML:
`postman/collections/OrangeHRM Open Source - REST API v2 docs/`. It is the REST API v2 reference (490 requests, one per
operation in `postman/specs/orangehrm-v2.json`, checked 2026-12-15) with an expected-result test on every request.

Role-based and end-to-end API checks live in the pytest suite (`tests/api/`, see
[run-options.md](run-options.md)), not in Postman.

> **Local stack only.** The collection contains `POST`, `PUT` and `DELETE` requests. Do not run the whole collection
> against the public demo or any instance whose data you need.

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

`postman/environments/OrangeHRM Local.environment.yaml` holds two variables:

| Variable | Meaning |
|----------|---------|
| `baseUrl` | `http://localhost:8080/web/index.php`. Requests are built as `{{baseUrl}}/api/v2/...` |
| `clientId` | OAuth 2.0 client id of the **public** client (Authorization Code + PKCE, no secret) |

`clientId` is an identifier, not a secret. `python scripts/seed_local_data.py` creates the client if it is missing and
logs the id on every run:

```text
INFO OAuth clientId for Postman: <32-hex-id>  (redirect URI https://oauth.pstmn.io/v1/callback)
```

The id differs per install, so paste yours into the environment file.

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
2. Import `postman/` into Postman (or open the folder in Local View) and select the `OrangeHRM Local` environment.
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

* All 490 request files parse as YAML and all 490 test scripts compile.
* Of the 106 `GET` requests with no path id, 60 returned 200 against the local seeded stack: 48 matched the documented
  shape and 12 did not (listed above). The other 46 returned errors with their placeholder values.
* **Not verified:** everything else was not sent, and nothing has been run in the Postman app or Collection Runner.
  `postman collection lint` has not been run (no Postman CLI installed).
