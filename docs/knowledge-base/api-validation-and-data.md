# API Validation and Data

These tests check that the API refuses bad input, explains why, and handles records correctly from creation to deletion.

Source: [`test_api_validation.py`](../../tests/api/test_api_validation.py), [`test_api_crud.py`](../../tests/api/test_api_crud.py) · [All pages](README.md)

**Status codes used below:** 200 means success, 400 means the request can't be understood, 404 means not found, and 422 means the request was understood but a value is invalid.

## Validation

### Invalid query parameters are named

`test_invalid_query_parameters_are_rejected_with_the_offending_key` · runs 3 times · TC-API-009 · REQ-11.3

- **Checks:** a page size of `abc`, a negative offset and an unknown sort field each return 422 and name the parameter that's wrong.
- **Why it matters:** an error that names the problem can be fixed quickly. One that doesn't, or a server crash, can't.
- **Pass means:** each bad value was refused, and only that parameter was blamed.
- **Fail means:** a bad value was accepted, caused a different error, or the wrong parameter was named.
- **Latest result:** passed on the public demo and locally (December 16, 2026).

### Nonexistent employee returns 404

`test_nonexistent_employee_returns_404` · TC-API-025 · REQ-11.3

- **Checks:** asking for an employee who doesn't exist should return 404, as the API specification says.
- **Why it matters:** programs need to tell "not found" from "badly formed request".
- **Pass means:** the defect has been fixed. The suite reports this as a failure on purpose, so that someone removes the expected-failure marker.
- **Fail means:** this is the expected result today. The API returns 422 instead.
- **Latest result:** expected failure on the public demo and locally (December 16, 2026). See [BUG-ORANGEHRM-001](case-studies.md#the-wrong-error-for-a-missing-employee).

### Unknown address returns 404

`test_unknown_route_returns_404` · TC-API-010 · REQ-11.3

- **Checks:** calling an API address that doesn't exist returns 404.
- **Why it matters:** a typo in an address should give a clear answer, not a false success or a server error.
- **Pass means:** the unknown address was reported as not found.
- **Fail means:** the API returned something misleading.
- **Latest result:** passed on the public demo and locally (December 16, 2026).

### Invalid employee details are rejected

`test_invalid_employee_body_is_rejected_and_creates_nothing` · runs 5 times · TC-API-011 · REQ-11.3

- **Checks:** creating an employee with missing names, or with names of 31 characters, returns 422 and names the invalid fields. Afterwards, no employee has the name that was sent, or a blank name.
- **Why it matters:** an API can report an error and still save a partial record. Looking for the employee afterwards rules that out, even while other tests add people.
- **Pass means:** every bad request was refused, explained and left no data behind.
- **Fail means:** bad data was accepted, the wrong field was named, or a record was created anyway.
- **Limits:** names one character over the limit are refused, but it doesn't check that 30 characters are accepted.
- **Latest result:** passed locally (December 16, 2026), skipped on the public demo.

### Weak password is rejected

`test_weak_password_is_rejected_when_creating_a_user` · TC-API-012 · REQ-11.3

- **Checks:** creating a user with the password `abc` through the API returns 422, and the user isn't created.
- **Why it matters:** rules enforced only in the website can be bypassed by calling the API directly.
- **Pass means:** the server itself enforces a password rule.
- **Fail means:** accounts with weak passwords can be created.
- **Limits:** it tries one very short password, not every rule in the policy.
- **Latest result:** passed locally (December 16, 2026), skipped on the public demo.

### Malformed JSON is rejected

`test_malformed_json_body_is_rejected_and_changes_nothing` · TC-API-024 · REQ-11.3

- **Checks:** an update that's cut off partway through should return 400 and leave the employee's job details unchanged.
- **Why it matters:** a network problem or a faulty program can send an incomplete request. It must never damage data.
- **Pass means:** the defect has been fixed. The suite reports this as a failure on purpose, so that someone removes the expected-failure marker.
- **Fail means:** this is the expected result today. The API answers 200 and erases the job details.
- **Latest result:** expected failure locally (December 16, 2026), skipped on the public demo because it changes data. See [BUG-ORANGEHRM-002](case-studies.md#a-broken-request-that-erased-data).

## Data lifecycles

### Employee full lifecycle

`test_employee_full_lifecycle` · TC-API-013 · REQ-11.4

- **Checks:** one employee's record from start to finish, confirming each step:
  1. Create the employee. There is now one employee with its ID.
  2. Read the record back. The details match.
  3. Change the last name, then read it again. The change was saved.
  4. Try to create another employee with the same ID. It's refused, and there is still only one.
  5. Delete the employee. The record is gone, and nobody has its ID.
- **Why it matters:** a success code only says the API *thinks* it worked. Reading the data back proves it did.
- **Pass means:** create, read, update and delete all work, and employee IDs stay unique.
- **Fail means:** the step that failed shows which operation is broken.
- **Limits:** it counts only employees with its own ID, which is unique to the run, so other tests adding or deleting employees at the same time don't affect it. The search by ID also matches names, so the count checks the ID exactly.
- **Latest result:** passed locally (December 16, 2026), skipped on the public demo.

### Deleting a nonexistent employee returns 404

`test_deleting_a_nonexistent_employee_is_a_404` · TC-API-014 · REQ-11.4

- **Checks:** deleting an employee who doesn't exist returns 404.
- **Why it matters:** reporting success would hide a wrong ID, and the intended record would still be there.
- **Pass means:** the API said there was nothing to delete.
- **Fail means:** the API reported success or returned a different error.
- **Latest result:** passed locally (December 16, 2026), skipped on the public demo.

### Job titles can be managed and stay unique

`test_job_title_lifecycle_and_uniqueness` · TC-API-015 · REQ-11.4

- **Checks:** a job title can be created, renamed and deleted, and a second title with the same name is refused.
- **Why it matters:** duplicate job titles would split employees across two versions of the same role in reports.
- **Pass means:** each operation worked, and the duplicate was refused.
- **Fail means:** an operation didn't work, or duplicates are allowed.
- **Latest result:** passed locally (December 16, 2026), skipped on the public demo.
