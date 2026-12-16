# Bug Reports

Defects found while testing OrangeHRM. Each report follows [orangehrm-bug-report-template.md](orangehrm-bug-report-template.md). Link defects back to the Requirement ID and Test Case ID so they stay traceable (see `docs/traceability/requirements-traceability-matrix.md`).

| ID | Title | Severity | Priority | Status | Requirement | Test Case |
|---|---|---|---|---|---|---|
| [BUG-ORANGEHRM-001](BUG-ORANGEHRM-001-nonexistent-employee-returns-422-instead-of-404.md) | REST API returns 422 "Invalid Parameter" instead of 404 "Record Not Found" for a nonexistent employee | Low | Low | New | REQ-11.3 | TC-API-025 |
| [BUG-ORANGEHRM-002](BUG-ORANGEHRM-002-malformed-json-body-silently-treated-as-empty.md) | Malformed JSON body is silently treated as empty; an update with a truncated body returns 200 and wipes job details | High | Medium | New | REQ-11.3 | TC-API-011 |

Notes

- Both are API findings (no screenshots); the captured request/response is in each report's Evidence section.
- BUG-ORANGEHRM-001 is tracked by TC-API-025 and BUG-ORANGEHRM-002 by TC-API-024; both are strict `xfail` tests that fail loudly once the defect is fixed (remove the marker then).
