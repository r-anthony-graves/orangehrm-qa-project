# OrangeHRM Bug Report

## Defect ID

BUG-ORANGEHRM-006

## Title

Double-clicking Save creates the record twice, so one expense of 12.50 becomes a claim for 25.00

## Reported By

Ray Graves

## Date Reported

2026-12-17

## Environment

- Application: OrangeHRM 5.9.1, local instance (`http://localhost:8080`)
- Browser: Chromium (Playwright)
- OS: Windows 11
- Test Build/Version: OrangeHRM 5.9.1 (local). Not checked on the public demo, because reproducing it creates data
- URL: `/web/index.php/claim/submitClaim/id/{id}`, `/claim/submitClaim`, `/pim/addEmployee`, `/recruitment/addCandidate`

## Related Requirement

REQ-18.1 (Clicking Twice)

## Related Test Case

TC-ERR-001 (`test_double_click_adds_one_record` in `tests/site/test_human_error.py`), a strict `xfail` test that asserts the correct behaviour.

## Severity

High

## Priority

High

## Preconditions

- Signed in as an Admin user, unless a step says otherwise, on a **local or test instance**. These steps create data, so don't run them on a shared one.
- An expense type and a claim event exist.
- An employee has an open claim.

## Steps to Reproduce

1. Sign in as the employee and open the claim.
2. Click **Add** under Expenses and enter a type, a date and the amount 12.50.
3. **Double-click** Save.

## Expected Result

One expense is saved. The second click is ignored, or the server refuses the copy.

## Actual Result

Two identical expenses are saved and the claim total is 25.00. The same happens with a new claim, a new candidate, and a new employee whose Employee Id is blank.

## Screenshot / Evidence

Captured on the local instance, 2026-12-17:

```text
POST /api/v2/claim/requests/259/expenses  {"expenseTypeId":296, "date":"2026-12-17", "amount":"12.50"}
HTTP 200  {"data":{"id":130, "amount":12.5, ...}}
POST /api/v2/claim/requests/259/expenses  {"expenseTypeId":296, "date":"2026-12-17", "amount":"12.50"}
HTTP 200  {"data":{"id":131, "amount":12.5, ...}}
Claim page: Total Amount (Canadian Dollar) : 25.00

POST /api/v2/pim/employees (twice, Employee Id blank)
HTTP 200, empNumber 3528 and HTTP 200, empNumber 3529
```

## Status

New

## Notes

**Suspected cause (from reading the source, not confirmed by a code change):** the forms hide behind a loading state only after the first click has been handled, so a quick second click still sends the form (`AddExpenseModal.vue` and `SaveEmployee.vue` don't check `isLoading` in `onSave`).

**Suggested fix:** ignore Save while a save is running. For money, also have the server refuse a repeat of the same request.

**Impact:** an employee can be paid twice for one expense unless the approver notices. Duplicate people and candidates have to be found and deleted by hand. An employee with an Employee Id was saved only once, because the ID must be unique. Leave was booked only once, because the second request overlaps the first.
