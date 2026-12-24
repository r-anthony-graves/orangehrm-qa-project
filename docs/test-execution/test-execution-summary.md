# OrangeHRM Test Execution Summary

## Test Cycle Information

| Field | Details |
|---|---|
| Project | OrangeHRM QA Portfolio |
| Test Cycle | Cycle 1 |
| Tester | Ray Graves |
| Execution Date | December 17, 2026 |
| Method | Automated (pytest and Playwright) |
| Browsers | Chromium, Firefox, WebKit |
| Operating System | Windows 11 |
| Environments | Public OrangeHRM demo; local OrangeHRM 5.9.1 with [seed data](../database/seed-data.md) |

---

## Summary

Of 229 test cases, 218 passed and ten failed because of known, open defects. One was run but isn't verified, because it needs a person to review the layout.

Three open defects have High severity:

- **BUG-ORANGEHRM-006:** a double-click on Save can enter an expense twice, so it can be paid twice.
- **BUG-ORANGEHRM-007:** saving from a screen opened earlier erases another person's change.
- **BUG-ORANGEHRM-002:** an incomplete API request can erase an employee's job details while reporting success.

---

## Test Case Results

| Metric | Count |
|---|---:|
| Total test cases | 229 |
| Passed | 218 |
| Failed (known defects) | 10 |
| Not verified | 1 |
| Blocked | 0 |
| Not run | 0 |

| Test case | Status | Reason |
|---|---|---|
| TC-API-024 | Failed | BUG-ORANGEHRM-002 |
| TC-API-025 | Failed | BUG-ORANGEHRM-001 |
| TC-SITE-019 | Failed | BUG-ORANGEHRM-003 |
| TC-SITE-020 | Failed | BUG-ORANGEHRM-004 |
| TC-SITE-045 | Failed | BUG-ORANGEHRM-005 |
| TC-ERR-001 | Failed | BUG-ORANGEHRM-006 |
| TC-ERR-006 | Failed | BUG-ORANGEHRM-010 |
| TC-ERR-011 | Failed | BUG-ORANGEHRM-009 |
| TC-ERR-021 | Failed | BUG-ORANGEHRM-007 |
| TC-ERR-030 | Failed | BUG-ORANGEHRM-008 |
| TC-UI-001 | Not verified | Layout screenshots need a person to review them |

The [traceability matrix](../traceability/requirements-traceability-matrix.md#latest-results) lists the three layout scenarios that aren't verified.

These counts are manual test cases from the matrix. The next table counts automated test results, so the numbers are different: one automated test can cover several test cases, or run several times with different inputs.

---

## Automated Test Results

| Tests | Public demo | Local OrangeHRM 5.9.1 |
|---|---|---|
| Browser, Chromium | 26 passed, 5 skipped | 31 passed |
| Browser, Firefox | 26 passed, 5 skipped | 31 passed |
| Browser, WebKit | 26 passed, 5 skipped | 31 passed |
| API | 21 passed, 47 skipped, 1 expected failure | 67 passed, 2 expected failures |
| Full-site browser tests, Chromium | Not run there (they change data) | 434 passed, 12 expected failures |
| A/B parity, PHP against OrangeHRM-Python | Not run there (needs both apps) | 230 passed |
| Whole suite on a fresh OrangeHRM-Python | Not run there | 763 passed, 13 expected failures, 0 failed |

Skipped tests create data or need prepared accounts, so they don't run on the shared demo. All of them ran locally.

### OrangeHRM-Python, the port that replaces the PHP app

The same suite tests the port in three ways (see [testing two apps](dual-target.md)). Results from December 24, 2026:

| Check | What it shows | Result |
|---|---|---|
| Conformance | The REST API Suite collection runs against the port itself | 97 of 97 checks passed |
| A/B parity | The same 228 requests sent to PHP and the port give the same status, content type and shape; two more tests prove the comparison can fail | 230 of 230 passed, no differences (the [register](../parity/known-differences.md) is empty) |
| Port regression | A whole run on a freshly seeded port, compared with the last accepted run | 763 passed, 13 expected failures, 0 failed, nothing changed since the baseline |

An expected failure is a test marked as a known defect; it would fail the run if it began to pass or failed differently. None failed unexpectedly.

### Final check against the public demo

Before the full-site tests were added, the suite was run once more as a single command (`python -m pytest -n 3`), in Chromium:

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
| High | 3 |
| Medium | 4 |
| Low | 3 |

| Defect | Severity | Priority | Status |
|---|---|---|---|
| [BUG-ORANGEHRM-001](../bug-reports/BUG-ORANGEHRM-001-nonexistent-employee-returns-422-instead-of-404.md): wrong error for a missing employee | Low | Low | New |
| [BUG-ORANGEHRM-002](../bug-reports/BUG-ORANGEHRM-002-malformed-json-body-silently-treated-as-empty.md): malformed request erases job details | High | Medium | New |
| [BUG-ORANGEHRM-003](../bug-reports/BUG-ORANGEHRM-003-education-record-cannot-be-deleted.md): education records can't be deleted | Medium | Medium | New |
| [BUG-ORANGEHRM-004](../bug-reports/BUG-ORANGEHRM-004-membership-without-amount-cannot-be-edited.md): a membership without an amount can't be edited | Medium | Medium | New |
| [BUG-ORANGEHRM-005](../bug-reports/BUG-ORANGEHRM-005-organization-unit-without-description-cannot-be-edited.md): an organization unit with only a name can't be edited | Medium | Medium | New |
| [BUG-ORANGEHRM-006](../bug-reports/BUG-ORANGEHRM-006-double-clicking-save-creates-duplicate-records.md): a double-click saves the record twice | High | High | New |
| [BUG-ORANGEHRM-007](../bug-reports/BUG-ORANGEHRM-007-saving-from-an-old-screen-erases-another-change.md): saving from an old screen erases another person's change | High | High | New |
| [BUG-ORANGEHRM-008](../bug-reports/BUG-ORANGEHRM-008-employee-import-drops-unreadable-values.md): an import drops values it can't read | Medium | Medium | New |
| [BUG-ORANGEHRM-009](../bug-reports/BUG-ORANGEHRM-009-emoji-in-a-name-causes-a-server-error.md): an emoji in a name causes a server error | Low | Low | New |
| [BUG-ORANGEHRM-010](../bug-reports/BUG-ORANGEHRM-010-future-birth-date-is-accepted.md): a birth date in the future is accepted | Low | Low | New |

---

## Remaining Risks

- The full-site tests were run in Chromium only, and only against a local OrangeHRM.
- Email, LDAP sign-in and team-chat notifications weren't tested beyond their forms, because they need other servers.
- Three layout scenarios need a person to review the screenshots.
- OrangeHRM closes a half-filled form without a warning, and accepts expenses dated more than a year ahead. Neither is reported as a defect, because no requirement forbids it.
- Performance, accessibility and Linux weren't tested.
- Some passing tests only confirm that a screen opens. The **Limits** notes in the [test knowledge base](../knowledge-base/README.md) say what each test doesn't prove.

---

## Evidence

- **Selected screenshots and explanations:** [test knowledge base](../knowledge-base/README.md)
- **Full screenshots:** `evidence/screenshots/<Requirement ID>/`, created when the tests run
- **HTML reports, videos and traces:** `artifacts/`, created when the tests run

Generated files aren't stored in the repository. See [run options](run-options.md) to create them.
