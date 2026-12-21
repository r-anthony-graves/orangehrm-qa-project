# API Access and Response Format

These tests check who can call the API and whether its responses are consistent. They only read data, so they run against both the public demo and a local OrangeHRM.

Source: [`test_api_auth.py`](../../tests/api/test_api_auth.py), [`test_api_contract.py`](../../tests/api/test_api_contract.py) · [All pages](README.md)

## Access

### Anonymous requests are rejected

`test_anonymous_request_is_rejected` · runs 5 times · TC-API-001 · REQ-11.1

- **Checks:** without signing in, five endpoints (employees, employee count, job titles, users and leave types) return 401 and no data.
- **Why it matters:** the API holds personal data. Hiding a page in the website doesn't help if the API behind it is open.
- **Pass means:** all five refused the request, and none included records in the error.
- **Fail means:** an endpoint may be exposing data to anyone. Investigate this first.
- **Limits:** it covers these five endpoints, not every endpoint.
- **Latest result:** passed on the public demo and locally (December 16, 2026).

### Wrong credentials don't create a session

`test_invalid_credentials_do_not_create_a_session` · TC-API-002 · REQ-11.1

- **Checks:** signing in with a made-up username and password doesn't produce a usable session.
- **Why it matters:** showing an error isn't enough if a working session is created anyway.
- **Pass means:** the login was refused.
- **Fail means:** bad credentials were accepted. This would be a serious security defect.
- **Limits:** the test would also pass if the login page couldn't be reached, so read it together with the next test.
- **Latest result:** passed on the public demo and locally (December 16, 2026).

### A signed-in administrator can read data

`test_valid_admin_session_can_read` · TC-API-003 · REQ-11.1

- **Checks:** a signed-in administrator can read the employee list, which refuses anonymous requests.
- **Why it matters:** it proves the rejections above are caused by access control, not by an API that's down for everyone.
- **Pass means:** the request worked and at least one employee was found.
- **Fail means:** login or the employee endpoint is broken, or the site has no employees.
- **Latest result:** passed on the public demo and locally (December 16, 2026).

## Response format

### Lists share one structure

`test_list_endpoint_follows_the_response_envelope` · runs 6 times · TC-API-004 · REQ-11.2

- **Checks:** six list endpoints return JSON with the same three parts (`data`, `meta` and `rels`), and the total is never smaller than the number of records returned.
- **Why it matters:** programs that use the API depend on this structure. Changing it would break them.
- **Pass means:** all six lists follow the same format.
- **Fail means:** an endpoint's format changed. The name of the failed case shows which one.
- **Latest result:** passed on the public demo and locally (December 16, 2026).

### Employee records have the expected fields

`test_employee_records_expose_the_documented_fields` · TC-API-005 · REQ-11.2

- **Checks:** each employee returned has an employee number, first name, last name and employee ID, and the number is an integer.
- **Why it matters:** other programs need these fields to identify people.
- **Pass means:** every record checked had all four fields.
- **Fail means:** a field was removed or renamed, or its type changed.
- **Limits:** it samples up to five employees and checks that the fields exist, not that their values are correct.
- **Latest result:** passed on the public demo and locally (December 16, 2026).

### Pages of results don't overlap

`test_pagination_pages_do_not_overlap_and_total_is_stable` · TC-API-006 · REQ-11.2

- **Checks:** the first two pages of employees share no records, and both report the same total.
- **Why it matters:** overlapping pages cause duplicates or missing people in exports and reports.
- **Pass means:** paging returned different employees each time, with a steady total.
- **Fail means:** paging is broken, or the number of employees kept changing during ten attempts.
- **Limits:** it sorts by employee number. The default sort, by last name, has no tie-breaker, so two people with the same last name can swap places between two requests and one of them appears on both pages; that is not what this test is about. It compares pages read while the total stayed the same, because other tests and demo visitors add and delete employees. It needs at least three employees and skips itself if there are fewer. That happened on the demo earlier on December 16.
- **Latest result:** passed on the public demo and locally (December 16, 2026).

### The employee count matches the list

`test_employee_count_matches_list_total` · TC-API-007 · REQ-11.2

- **Checks:** the separate count endpoint and the employee list report the same number.
- **Why it matters:** two different totals for the same thing make both hard to trust.
- **Pass means:** the two numbers matched.
- **Fail means:** they're calculated differently, or the number of employees kept changing during ten attempts.
- **Latest result:** passed on the public demo and locally (December 16, 2026).

### Name filter returns only matches

`test_name_filter_returns_only_matching_employees` · TC-API-008 · REQ-11.2

- **Checks:** filtering by an employee's last name returns that employee, and every result contains the search text.
- **Why it matters:** a filter can fail in two ways: missing the right person or including the wrong ones. This checks both.
- **Pass means:** the right employee was found, with no unrelated results.
- **Fail means:** the filter missed someone or returned people who don't match.
- **Latest result:** passed on the public demo and locally (December 16, 2026).
