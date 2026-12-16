# Case Studies

Three investigations from this project: two product defects and one test failure that turned out not to be a defect.

## A broken request that erased data

**Defect:** [BUG-ORANGEHRM-002](../bug-reports/BUG-ORANGEHRM-002-malformed-json-body-silently-treated-as-empty.md) · Severity: High · Priority: Medium

**What happened:** the API was sent an update to an employee's job details, but the request was cut off partway through. It should have been refused with a 400 error. Instead, the API answered 200 (success) and erased the joined date, job title, employment status, department and location.

**Why it matters:** the caller is told the update worked when it actually destroyed data. Nothing in the response hints at a problem.

**How it was narrowed down:** several kinds of broken request all got the same response as an empty one. That pointed to one shared cause instead of a problem in a single endpoint. Reading the source supported this: when the request body can't be parsed, the code ignores it without raising an error.

**Why High severity but Medium priority:** the result is silent data loss, but it takes a faulty client to trigger it. Normal use of the website doesn't.

**What the suite does now:** [a test](api-validation-and-data.md#malformed-json-is-rejected) repeats the problem on a temporary employee and is marked as an expected failure. It will raise an alert when the defect is fixed.

## The wrong error for a missing employee

**Defect:** [BUG-ORANGEHRM-001](../bug-reports/BUG-ORANGEHRM-001-nonexistent-employee-returns-422-instead-of-404.md) · Severity: Low · Priority: Low

**What happened:** asking the API for an employee who doesn't exist returns 422 "Invalid Parameter". The API specification says 404 "Record Not Found", and six similar endpoints do return 404.

**Why it matters:** a program using the API can't tell "this employee was deleted" from "I sent a badly formed ID".

**The other side of the argument:** this could be deliberate. A restricted user gets the same answer for an employee who doesn't exist and one they aren't allowed to see, which avoids revealing which IDs are real. The bug report says so, and explains why it's still a defect: it contradicts the specification, and it also affects administrators, who can see everyone.

**What the suite does now:** [a test](api-validation-and-data.md#nonexistent-employee-returns-404) expects the documented 404 and is marked as an expected failure.

## A failure that wasn't a product bug

**What happened:** on December 16, 2026, the test for [invalid filter dates](recruitment.md#invalid-filter-date-is-rejected) failed on the public demo, even after its automatic retries. It was the only failure in that run.

**What the evidence showed:** the failure screenshot showed OrangeHRM correctly rejecting the date. Only the wording was different:

| | Message |
|---|---|
| Expected by the test | Should be a valid date in **yyyy-mm-dd** format |
| Shown by the demo | Should be a valid date in **yyyy-dd-mm** format |

The demo, using year-day-month:

![Date filter on the public demo showing an error that asks for yyyy-dd-mm](images/date-format-demo.png)

A local OrangeHRM, using year-month-day:

![Date filter on a local OrangeHRM showing an error that asks for yyyy-mm-dd](images/date-format-local.png)

**Likely cause:** the date format is a site setting, and the demo is shared, so someone had probably changed it. Retrying couldn't help, because the setting stayed the same.

**The fix:** the test now accepts any date format in the message. It still fails if the error doesn't appear. It then passed on the demo and locally in all three browsers.

**The trade-off:** the test no longer notices if the message names the wrong format. That's acceptable because its purpose is to prove that bad dates are rejected.

**The lesson:** a test should depend only on the behaviour it's meant to check, especially in an environment other people can change.
