# A/B Parity: PHP OrangeHRM and OrangeHRM-Python

These tests send the same request to the original PHP OrangeHRM and to [OrangeHRM-Python](https://github.com/r-anthony-graves/orangehrm-python), the port that replaces it, and compare the answers. A client that works against one should work against the other.

They compare what a client relies on: the status code, the content type, the shape of the JSON (same fields, same kinds of value) and, for an error, the whole message. They do not compare ids, dates or names, which two installations never share. Only reads and refused requests are sent, so neither app changes.

Both apps must be local and seeded. Set `PARITY_PHP_URL` and `PARITY_PY_URL`, or let [`regression.py run port --php-url`](../test-execution/regression-runs.md) start a fresh port and set them. Without both the tests are skipped. A difference that is understood is listed in [known differences](../parity/known-differences.md) and shows as an expected failure.

Source: [`test_parity.py`](../../tests/parity/test_parity.py), [`test_diff_engine.py`](../../tests/parity/test_diff_engine.py) · [All pages](README.md)

### Every read answers alike

`test_read_parity` · runs once for each list-style GET operation of the REST API reference (106) · REQ-11.5

- **Checks:** the administrator gets the same status, content type and JSON shape from both apps. Where the API needs a parameter (a date range, for example) one is supplied.
- **Why it matters:** this is the widest check that the port keeps the original's API contract.
- **Pass means:** no difference in status, content type or shape.
- **Fail means:** the failure names the endpoint and the field or status that differs. Decide whether the port or the test is wrong, then fix it or add the difference to the register.
- **Limits:** values are not compared, so a wrong number in the right field passes. The conformance suite covers values on each app.
- **Latest result:** 106 of 106 passed (December 24, 2026).

### Each role gets the same access

`test_role_access_parity` · runs 90 times (6 roles by 15 endpoints) · REQ-11.5

- **Checks:** an employee, supervisor, hiring manager, interviewer, project administrator and reviewer ask both apps for the same 15 endpoints and must get the same status and shape.
- **Why it matters:** a permission the port grants and PHP refuses is a data leak; the reverse breaks someone's job.
- **Pass means:** both apps allow and refuse the same combinations.
- **Fail means:** the case name shows the user and endpoint; a 200 on the port and a 403 on PHP is the serious case.
- **Limits:** reads only, and only these 15 endpoints.
- **Latest result:** 90 of 90 passed (December 24, 2026).

### Signed-out requests are refused alike

`test_signed_out_parity` · runs 15 times · REQ-11.5

- **Checks:** with no session, both apps give the same refusal for 15 endpoints.
- **Why it matters:** an open endpoint on one app is an unauthenticated data leak.
- **Pass means:** the same status and error body from both.
- **Fail means:** one app answers a signed-out request differently.
- **Limits:** it does not test expired or tampered sessions.
- **Latest result:** 15 of 15 passed (December 24, 2026).

### A record that doesn't exist is refused alike

`test_unknown_record_parity` · runs 7 times · REQ-11.5

- **Checks:** asking for an id that does not exist returns the same status and message from both apps.
- **Why it matters:** clients show the error text and branch on its status.
- **Pass means:** identical status and error body.
- **Fail means:** the message or status differs between the apps.
- **Limits:** seven kinds of record.
- **Latest result:** 7 of 7 passed (December 24, 2026).

### An empty create is refused alike

`test_empty_create_parity` · runs 10 times · REQ-11.5

- **Checks:** posting an empty body to a create endpoint is refused with the same list of missing fields by both apps. Nothing is created.
- **Why it matters:** validation is the part of an API most likely to be ported slightly differently.
- **Pass means:** both apps answer 422 with the same invalid-field list.
- **Fail means:** a field required on one app is not required on the other, or the message differs.
- **Limits:** it checks only the empty case, not each field's rules. [API validation](api-validation-and-data.md) covers those on each app.
- **Latest result:** 10 of 10 passed (December 24, 2026).

### The comparison notices real differences

`test_diff_engine_notices_real_differences`

- **Checks:** the comparison reports a different status, content type, missing field, changed kind of value and different error message.
- **Why it matters:** a parity suite that cannot fail proves nothing. This shows it can.
- **Pass means:** each of the five differences was reported.
- **Fail means:** the comparison would let that kind of difference through.
- **Limits:** it tests the comparison, not either app.
- **Latest result:** passed (December 24, 2026). Needs no running app.

### The comparison ignores noise

`test_diff_engine_ignores_noise`

- **Checks:** different ids, names, dates, totals and list lengths are not reported, and an empty (`null`) field fits any value.
- **Why it matters:** two installations never hold the same data; reporting that would bury the real differences.
- **Pass means:** no difference reported, though the values differ.
- **Fail means:** the comparison is too strict and would fail on harmless data.
- **Limits:** it tests the comparison, not either app.
- **Latest result:** passed (December 24, 2026). Needs no running app.
