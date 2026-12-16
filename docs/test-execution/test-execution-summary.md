# OrangeHRM Test Execution Summary

## Test Cycle Information

| Field | Details |
|---|---|
| Project | OrangeHRM QA Portfolio |
| Test Cycle | Cycle 1 |
| Tester | Ray Graves |
| Execution Date | December 16, 2026 |
| Method | Automated (pytest and Playwright) |
| Browsers | Chromium, Firefox, WebKit |
| Operating System | Windows 11 |
| Environments | Public OrangeHRM demo; local OrangeHRM 5.9.1 with [seed data](../database/seed-data.md) |

---

## Summary

Of 67 test cases, 60 passed and two failed because of known, open defects. Three were run but aren't verified, because their tests don't check the expected result. Two haven't been run yet.

The most important open issue is **BUG-ORANGEHRM-002** (High severity): an incomplete API request can erase an employee's job details while reporting success.

---

## Test Case Results

| Metric | Count |
|---|---:|
| Total test cases | 67 |
| Passed | 60 |
| Failed (known defects) | 2 |
| Not verified | 3 |
| Blocked | 0 |
| Not run | 2 |

| Test case | Status | Reason |
|---|---|---|
| TC-API-024 | Failed | BUG-ORANGEHRM-002 |
| TC-API-025 | Failed | BUG-ORANGEHRM-001 |
| TC-LEAVE-002 | Not verified | The test doesn't submit an empty form, so it doesn't prove the fields are required |
| TC-PIM-005 | Not verified | The test checks that the Search button is there, but doesn't search |
| TC-UI-001 | Not verified | Layout screenshots need a person to review them |
| TC-LOGIN-004 | Not run | No automated test yet for a blank password on its own |
| TC-PIM-003 | Not run | No automated test yet for saving a new employee through the form |

Four passed test cases (TC-LOGIN-002, TC-DASH-001, TC-LEAVE-001 and TC-LOGOUT-002) also have one scenario each that isn't verified. The [traceability matrix](../traceability/requirements-traceability-matrix.md#latest-results) lists all 12 unverified scenarios.

These counts are manual test cases from the matrix. The next table counts automated test results, so the numbers are different: one automated test can cover several test cases, or run several times with different inputs.

---

## Automated Test Results

| Tests | Public demo | Local OrangeHRM 5.9.1 |
|---|---|---|
| Browser, Chromium | 26 passed, 5 skipped | 31 passed |
| Browser, Firefox | 26 passed, 5 skipped | 31 passed |
| Browser, WebKit | 26 passed, 5 skipped | 31 passed |
| API | 21 passed, 47 skipped, 1 expected failure | 67 passed, 2 expected failures |

Skipped tests create data or need prepared accounts, so they don't run on the shared demo. All of them ran locally.

### Final check against the public demo

The full suite was then run once more as a single command (`python -m pytest -n 3`), in Chromium:

| Passed | Failed | Skipped | Expected failure | Retries | Time |
|---:|---:|---:|---:|---:|---|
| 47 | 0 | 52 | 1 | 0 | 72 seconds |

This matches the results above: 26 browser tests and 21 API tests passed, and the expected failure is BUG-ORANGEHRM-001.

To repeat these runs, see [run options](run-options.md) and [local setup](local-setup.md).

Earlier the same day, TC-VAL-002 failed on the demo because the site's date format had changed. This was a problem in the test, not a product defect. The test was corrected before the results above. See the [case study](../knowledge-base/case-studies.md#a-failure-that-wasnt-a-product-bug).

---

## Defect Summary

| Severity | Open |
|---|---:|
| Critical | 0 |
| High | 1 |
| Medium | 0 |
| Low | 1 |

| Defect | Severity | Priority | Status |
|---|---|---|---|
| [BUG-ORANGEHRM-001](../bug-reports/BUG-ORANGEHRM-001-nonexistent-employee-returns-422-instead-of-404.md): wrong error for a missing employee | Low | Low | New |
| [BUG-ORANGEHRM-002](../bug-reports/BUG-ORANGEHRM-002-malformed-json-body-silently-treated-as-empty.md): malformed request erases job details | High | Medium | New |

---

## Remaining Risks

- TC-LOGIN-004 and TC-PIM-003 haven't been run.
- 12 scenarios aren't verified, including the Back button after logout (TS-LOGOUT-004), which affects data security.
- Performance, accessibility and Linux weren't tested.
- Some passing tests only confirm that a screen opens. The **Limits** notes in the [test knowledge base](../knowledge-base/README.md) say what each test doesn't prove.

---

## Evidence

- **Selected screenshots and explanations:** [test knowledge base](../knowledge-base/README.md)
- **Full screenshots:** `evidence/screenshots/<Requirement ID>/`, created when the tests run
- **HTML reports, videos and traces:** `artifacts/`, created when the tests run

Generated files aren't stored in the repository. See [run options](run-options.md) to create them.
