# Bug Reports

Defects found while testing OrangeHRM. Each report follows [orangehrm-bug-report-template.md](orangehrm-bug-report-template.md). Link defects back to the Requirement ID and Test Case ID so they stay traceable (see `docs/traceability/requirements-traceability-matrix.md`).

| ID | Title | Severity | Priority | Status | Requirement | Test Case |
|---|---|---|---|---|---|---|
| [BUG-ORANGEHRM-001](BUG-ORANGEHRM-001-nonexistent-employee-returns-422-instead-of-404.md) | REST API returns 422 "Invalid Parameter" instead of 404 "Record Not Found" for a nonexistent employee | Low | Low | New | REQ-11.3 | TC-API-025 |
| [BUG-ORANGEHRM-002](BUG-ORANGEHRM-002-malformed-json-body-silently-treated-as-empty.md) | Malformed JSON body is silently treated as empty; an update with a truncated body returns 200 and wipes job details | High | Medium | New | REQ-11.3 | TC-API-024 |
| [BUG-ORANGEHRM-003](BUG-ORANGEHRM-003-education-record-cannot-be-deleted.md) | An education record can't be deleted from an employee's profile; the request fails with "Records Not Found" | Medium | Medium | New | REQ-3.5 | TC-SITE-019 |
| [BUG-ORANGEHRM-004](BUG-ORANGEHRM-004-membership-without-amount-cannot-be-edited.md) | A membership saved without a subscription amount can't be edited; the empty amount is rejected as "Should be a number" | Medium | Medium | New | REQ-3.5 | TC-SITE-020 |
| [BUG-ORANGEHRM-005](BUG-ORANGEHRM-005-organization-unit-without-description-cannot-be-edited.md) | An organization unit saved without a Unit Id or description can't be edited; the change is refused with "Invalid Parameter" | Medium | Medium | New | REQ-4.6 | TC-SITE-045 |
| [BUG-ORANGEHRM-006](BUG-ORANGEHRM-006-double-clicking-save-creates-duplicate-records.md) | Double-clicking Save creates the record twice, so one expense of 12.50 becomes a claim for 25.00 | High | High | New | REQ-18.1 | TC-ERR-001 |
| [BUG-ORANGEHRM-007](BUG-ORANGEHRM-007-saving-from-an-old-screen-erases-another-change.md) | Saving personal details from a screen opened earlier erases another person's change without a warning | High | High | New | REQ-18.6 | TC-ERR-021 |
| [BUG-ORANGEHRM-008](BUG-ORANGEHRM-008-employee-import-drops-unreadable-values.md) | Importing employees drops birth dates and genders it can't read, and still reports success | Medium | Medium | New | REQ-18.8 | TC-ERR-030 |
| [BUG-ORANGEHRM-009](BUG-ORANGEHRM-009-emoji-in-a-name-causes-a-server-error.md) | An emoji in an employee's name causes a server error instead of a clear message | Low | Low | New | REQ-18.3 | TC-ERR-011 |
| [BUG-ORANGEHRM-010](BUG-ORANGEHRM-010-future-birth-date-is-accepted.md) | A birth date in the future is accepted | Low | Low | New | REQ-18.2 | TC-ERR-006 |

Notes

- BUG-ORANGEHRM-001 and 002 are API findings. BUG-ORANGEHRM-003 to 010 were found through the browser. The captured request/response is in each report's Evidence section.
- Each defect is tracked by its test case above, which is a strict `xfail` test. It fails loudly once the defect is fixed; remove the marker then.
