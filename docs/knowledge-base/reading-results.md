# How to Read the Results

A test result is evidence about one specific behaviour, not a verdict on the whole application. This page explains each result you'll see in the reports and what to do about it.

## What each result means

| Result | Meaning | What to do |
|---|---|---|
| **Passed** | Everything the test checked was true. | Nothing. Check the entry's **Limits** before assuming more than it proves. |
| **Failed** | Something the test checked wasn't true, or a step couldn't be completed. | Find out which of the causes below applies. |
| **Skipped** | The test chose not to run. Nothing was checked. | Read the reason. A skip is never evidence that something works. |
| **Expected failure** (`xfail`) | The test failed because of a known, documented defect. | Nothing new. The defect is still there. |
| **Unexpected pass** (`XPASS`) | A test marked as an expected failure passed. This suite counts it as a failure. | The defect may be fixed. Confirm it, then remove the marker. |
| **Rerun** | The test failed and was tried again. | If it then passed, look for a timing or network problem. |
| **Error** | Setup or cleanup broke, rather than the check itself. | Check the environment, login and test data first. |

## A failure isn't always a product bug

| Cause | Typical sign | Example from this project |
|---|---|---|
| Product defect | The wrong behaviour can be repeated by hand. | A broken request body [erases an employee's job details](case-studies.md#a-broken-request-that-erased-data). |
| Test too strict | The product behaves correctly, but the test expected something more specific. | The [date format failure](case-studies.md#a-failure-that-wasnt-a-product-bug). |
| Environment | Several unrelated tests fail, often with timeouts. | The public demo being slow or unavailable. |
| Test data | The records or accounts the test needs aren't there. | The demo had fewer than three employees, so the paging test skipped itself. |

## Why some tests are skipped

The public demo is shared, so a test that created or deleted records there would affect other people. Tests are split by what they need:

1. **Read-only tests** run anywhere, including the demo.
2. **Tests that change data** run only against a local OrangeHRM.
3. **Role tests** also need accounts created by the [seed script](../database/seed-data.md).

On the demo, 436 of the 484 results are skipped for this reason. Run locally, none are.

## Why failed tests are retried

The suite retries a failed test up to twice, because the demo can be slow. This hides brief network problems, but a real defect fails every time. A test that often needs a retry is worth investigating even if it ends up passing.

## Why known defects stay in the suite

The five known defects are marked as strict expected failures. The suite stays usable, the defects stay visible in every report, and the tests raise an alert as soon as the behaviour changes.

## Where the evidence is

After a run, `artifacts/reports/` holds the HTML report, with screenshots embedded. For a failed browser test, `artifacts/test-results/` also holds a screenshot, a video and a Playwright trace that replays each step. These files are generated on each run, so they aren't stored in the repository. See [run options](../test-execution/run-options.md) for the commands.
