# OrangeHRM Bug Report

## Defect ID

BUG-ORANGEHRM-004

## Title

A membership saved without a subscription amount can't be edited; the empty amount is rejected as "Should be a number"

## Reported By

Ray Graves

## Date Reported

2026-12-16

## Environment

- Application: OrangeHRM 5.9.1, local instance (`http://localhost:8080`)
- Browser: Chromium (Playwright)
- OS: Windows 11
- Test Build/Version: OrangeHRM 5.9.1 (local). Not checked on the public demo, because reproducing it creates data
- URL: `/web/index.php/pim/viewMemberships/empNumber/{empNumber}`

## Related Requirement

REQ-3.5 (Employee Profile Records)

## Related Test Case

TC-SITE-020 (`test_membership_without_an_amount_can_be_edited` in `tests/site/test_employee_profile.py`), a strict `xfail` test that asserts the correct behaviour.

## Severity

Medium

## Priority

Medium

## Preconditions

- Signed in as an Admin user on a **local or test instance**. These steps create data, so don't run them on a shared one.
- A membership exists (Admin > Qualifications > Memberships), and so does an employee to test with.

## Steps to Reproduce

1. Open the employee's profile and go to **Memberships**.
2. Add a membership, leave **Subscription Amount** blank, and save. It saves without a problem.
3. Click the pencil icon on that record.
4. Change another field, such as **Subscription Paid By**, and click **Save**.

## Expected Result

The change is saved. The amount is optional, so it can stay blank.

## Actual Result

The blank amount shows "Should be a number" as soon as the form opens. Clicking Save does nothing: no request is sent and the change is lost.

## Screenshot / Evidence

Captured on the local instance, 2026-12-16:

```text
POST /api/v2/pim/employees/159/memberships  {"subscriptionFee":"", ...}
HTTP 200  {"data":{"id":5, "subscriptionFee":null, ...}}

Edit form: Subscription Amount -> "Should be a number"
Save: no PUT request was sent
```

## Status

New

## Notes

**Suspected cause (from reading the source, not confirmed by a code change):** the blank amount is stored as `null`, and `EditMembership.vue` copies that `null` into the form. The `digitsOnlyWithDecimalPoint` rule in `client/src/core/util/validation/rules.ts` (line 133) accepts an empty string but not `null`.

**Suggested fix:** treat `null` as empty in the rule, or turn it into an empty string when the form loads.

**Impact:** the record can only be edited after entering an amount, even when there isn't one. Other forms that use the same rule may be affected, but weren't checked.
