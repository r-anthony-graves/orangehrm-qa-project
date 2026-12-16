# OrangeHRM Requirements Traceability Matrix

## Document Purpose

This traceability matrix connects requirements to test scenarios, test cases, priority, and evidence. It supports coverage analysis and helps confirm that each requirement has at least one related test.

Last full run: 2026-12-16. All 100 automated results were as expected: 98 passed and 2 were expected failures from known defects (see [Latest Results](#latest-results)). Rows marked **Pass** are backed by an automated test in `tests/`. Rows marked **Not Verified** have a test that opens the screen or captures a screenshot, but doesn't check the scenario itself. Rows marked **Not Run** have no automated test yet.

---

| Requirement ID | Requirement Name | Epic | Priority | Scenario ID | Test Case ID | Evidence Required | Status |
|---|---|---|---|---|---|---|---|
| REQ-1.1 | Valid User Login | Epic 1 Login and Authentication | High | TS-LOGIN-001 | TC-LOGIN-001 | Screenshot | Pass |
| REQ-1.2 | Invalid Login Error | Epic 1 Login and Authentication | High | TS-LOGIN-002 | TC-LOGIN-002 | Screenshot | Pass |
| REQ-1.3 | Required Login Fields | Epic 1 Login and Authentication | High | TS-LOGIN-003 | TC-LOGIN-003 | Screenshot | Pass |
| REQ-1.3 | Required Login Fields | Epic 1 Login and Authentication | High | TS-LOGIN-004 | TC-LOGIN-004 | Screenshot | Not Run |
| REQ-1.2 | Password Masking | Epic 1 Login and Authentication | High | TS-LOGIN-005 | TC-LOGIN-002 | Screenshot | Not Verified |
| REQ-2.1 | Dashboard Loads After Login | Epic 2 Dashboard Navigation | High | TS-DASH-001 | TC-DASH-001 | Screenshot | Pass |
| REQ-2.1 | Dashboard Widgets Visible | Epic 2 Dashboard Navigation | Medium | TS-DASH-002 | TC-DASH-001 | Screenshot | Not Verified |
| REQ-2.1 | Navigation Menu Visible | Epic 2 Dashboard Navigation | High | TS-DASH-003 | TC-DASH-001 | Screenshot | Pass |
| REQ-2.2 | Navigation Menu Access | Epic 2 Dashboard Navigation | High | TS-DASH-004 | TC-DASH-002 | Screenshot | Pass |
| REQ-3.1 | Add New Employee | Epic 3 PIM | High | TS-PIM-001 | TC-PIM-001 | Screenshot | Pass |
| REQ-3.1 | Add Employee Page Access | Epic 3 PIM | High | TS-PIM-002 | TC-PIM-002 | Screenshot | Pass |
| REQ-3.1 | Add Employee With Required Fields | Epic 3 PIM | High | TS-PIM-003 | TC-PIM-003 | Screenshot | Not Run |
| REQ-3.2 | Required Employee Fields | Epic 3 PIM | High | TS-PIM-004 | TC-PIM-004 | Screenshot | Pass |
| REQ-3.2 | Required Employee Fields | Epic 3 PIM | High | TS-PIM-005 | TC-PIM-004 | Screenshot | Pass |
| REQ-3.3 | Search Employee by Name | Epic 3 PIM | High | TS-PIM-006 | TC-PIM-005 | Screenshot | Not Verified |
| REQ-3.3 | Search Employee by ID | Epic 3 PIM | Medium | TS-PIM-007 | TC-PIM-005 | Screenshot | Not Verified |
| REQ-3.3 | No Records Search Message | Epic 3 PIM | Medium | TS-PIM-008 | TC-PIM-005 | Screenshot | Not Verified |
| REQ-3.4 | Edit Employee Information | Epic 3 PIM | Medium | TS-PIM-009 | TC-PIM-006 | Screenshot | Pass |
| REQ-3.4 | Save Employee Updates | Epic 3 PIM | Medium | TS-PIM-010 | TC-PIM-007 | Screenshot | Pass |
| REQ-4.1 | View System Users | Epic 4 Admin User Management | High | TS-ADMIN-001 | TC-ADMIN-001 | Screenshot | Pass |
| REQ-4.1 | System Users List | Epic 4 Admin User Management | High | TS-ADMIN-002 | TC-ADMIN-002 | Screenshot | Pass |
| REQ-4.1 | Search/Filter System Users | Epic 4 Admin User Management | Medium | TS-ADMIN-003 | TC-ADMIN-004 | Screenshot | Pass |
| REQ-4.2 | Add System User | Epic 4 Admin User Management | High | TS-ADMIN-004 | TC-ADMIN-005 | Screenshot | Pass |
| REQ-4.2 | Create System User | Epic 4 Admin User Management | High | TS-ADMIN-005 | TC-ADMIN-006 | Screenshot | Pass |
| REQ-4.3 | Required Fields for New User | Epic 4 Admin User Management | High | TS-ADMIN-006 | TC-ADMIN-003 | Screenshot | Pass |
| REQ-4.3 | Password Mismatch Validation | Epic 4 Admin User Management | High | TS-ADMIN-007 | TC-ADMIN-007 | Screenshot | Pass |
| REQ-5.1 | View Leave Module | Epic 5 Leave Management | High | TS-LEAVE-001 | TC-LEAVE-001 | Screenshot | Pass |
| REQ-5.1 | Leave Options Visible | Epic 5 Leave Management | Medium | TS-LEAVE-002 | TC-LEAVE-001 | Screenshot | Not Verified |
| REQ-5.2 | Apply for Leave | Epic 5 Leave Management | High | TS-LEAVE-003 | TC-LEAVE-003 | Screenshot | Pass |
| REQ-5.2 | Submit Leave Request | Epic 5 Leave Management | High | TS-LEAVE-004 | TC-LEAVE-004 | Screenshot | Pass |
| REQ-5.3 | Required Leave Fields | Epic 5 Leave Management | High | TS-LEAVE-005 | TC-LEAVE-002 | Screenshot | Not Verified |
| REQ-5.3 | Required Leave Date | Epic 5 Leave Management | High | TS-LEAVE-006 | TC-LEAVE-002 | Screenshot | Not Verified |
| REQ-5.4 | Approve Leave Request | Epic 5 Leave Management | High | TS-LEAVE-007 | TC-LEAVE-005 | Screenshot | Pass |
| REQ-6.1 | View Recruitment Candidates | Epic 6 Recruitment | Medium | TS-REC-001 | TC-REC-001 | Screenshot | Pass |
| REQ-6.1 | Candidate Records Page Loads | Epic 6 Recruitment | Medium | TS-REC-002 | TC-REC-001 | Screenshot | Pass |
| REQ-6.1 | Search/Filter Candidates | Epic 6 Recruitment | Medium | TS-REC-003 | TC-REC-003 | Screenshot | Pass |
| REQ-6.2 | Add Candidate | Epic 6 Recruitment | Medium | TS-REC-004 | TC-REC-002 | Screenshot | Pass |
| REQ-6.2 | Save Candidate Record | Epic 6 Recruitment | Medium | TS-REC-005 | TC-REC-004 | Screenshot | Pass |
| REQ-7.1 | View Personal Information | Epic 7 My Info | Medium | TS-MYINFO-001 | TC-MYINFO-001 | Screenshot | Pass |
| REQ-7.1 | Personal Information Readable | Epic 7 My Info | Medium | TS-MYINFO-002 | TC-MYINFO-001 | Screenshot | Pass |
| REQ-7.2 | Update Personal Information | Epic 7 My Info | Medium | TS-MYINFO-003 | TC-MYINFO-002 | Screenshot | Pass |
| REQ-7.2 | Saved Personal Information Persists | Epic 7 My Info | Medium | TS-MYINFO-004 | TC-MYINFO-003 | Screenshot | Pass |
| REQ-8.1 | Required Field Validation | Epic 8 Validation and Error Handling | High | TS-VAL-001 | TC-VAL-001 | Screenshot | Pass |
| REQ-8.1 | Incomplete Forms Not Saved | Epic 8 Validation and Error Handling | High | TS-VAL-002 | TC-VAL-001 | Screenshot | Pass |
| REQ-8.2 | Invalid Date Validation | Epic 8 Validation and Error Handling | Medium | TS-VAL-003 | TC-VAL-002 | Screenshot | Pass |
| REQ-8.2 | Invalid Email Validation | Epic 8 Validation and Error Handling | Medium | TS-VAL-004 | TC-VAL-003 | Screenshot | Pass |
| REQ-8.2 | Password Rules Validation | Epic 8 Validation and Error Handling | Medium | TS-VAL-005 | TC-VAL-004 | Screenshot | Pass |
| REQ-9.1 | Page Layout Consistency | Epic 9 UI and Usability | Low | TS-UI-001 | TC-UI-001 | Screenshot | Not Verified |
| REQ-9.1 | Button and Field Alignment | Epic 9 UI and Usability | Low | TS-UI-002 | TC-UI-001 | Screenshot | Not Verified |
| REQ-9.1 | Text Readability | Epic 9 UI and Usability | Low | TS-UI-003 | TC-UI-001 | Screenshot | Not Verified |
| REQ-9.2 | Save Button Functionality | Epic 9 UI and Usability | Medium | TS-UI-004 | TC-UI-002 | Screenshot | Pass |
| REQ-9.2 | Cancel Button Functionality | Epic 9 UI and Usability | Medium | TS-UI-005 | TC-UI-003 | Screenshot | Pass |
| REQ-9.2 | Reset Button Functionality | Epic 9 UI and Usability | Medium | TS-UI-006 | TC-UI-004 | Screenshot | Pass |
| REQ-10.1 | User Logout | Epic 10 Logout and Session Handling | High | TS-LOGOUT-001 | TC-LOGOUT-001 | Screenshot | Pass |
| REQ-10.1 | Redirect to Login After Logout | Epic 10 Logout and Session Handling | High | TS-LOGOUT-002 | TC-LOGOUT-001 | Screenshot | Pass |
| REQ-10.2 | Restricted Access After Logout | Epic 10 Logout and Session Handling | High | TS-LOGOUT-003 | TC-LOGOUT-002 | Screenshot | Pass |
| REQ-10.2 | Back Button Does Not Expose Data | Epic 10 Logout and Session Handling | High | TS-LOGOUT-004 | TC-LOGOUT-002 | Screenshot | Not Verified |
| REQ-11.1 | Authenticated API Access | Epic 11 REST API | High | TS-API-001 | TC-API-001 to TC-API-003 | Test report | Pass |
| REQ-11.2 | Consistent API Response Contract | Epic 11 REST API | Medium | TS-API-002 | TC-API-004 to TC-API-008 | Test report | Pass |
| REQ-11.3 | API Input Validation | Epic 11 REST API | High | TS-API-003 | TC-API-009 to TC-API-012, TC-API-024, TC-API-025 | Test report | Pass (defects open: BUG-ORANGEHRM-001, BUG-ORANGEHRM-002; TC-API-024/025 are strict xfail until fixed) |
| REQ-11.4 | Data Lifecycle and Integrity | Epic 11 REST API | Medium | TS-API-004 | TC-API-013 to TC-API-015 | Test report | Pass |
| REQ-11.5 | Role-Based API Access | Epic 11 REST API | High | TS-API-005 | TC-API-016 to TC-API-023 | Test report | Pass |

## Latest Results

Run on 2026-12-16, on Windows 11:

| Tests | Public demo | Local OrangeHRM 5.9.1 |
|---|---|---|
| Browser, Chromium | 26 passed, 5 skipped | 31 passed |
| Browser, Firefox | 26 passed, 5 skipped | 31 passed |
| Browser, WebKit | 26 passed, 5 skipped | 31 passed |
| API (Epic 11) | 21 passed, 47 skipped, 1 expected failure | 67 passed, 2 expected failures |

- **Skipped on the demo:** tests that create data or need seeded accounts run only locally. In the browser these are TC-ADMIN-006, TC-LEAVE-004/005, TC-MYINFO-003/TC-UI-002, TC-PIM-007 and TC-REC-004.
- **Expected failures:** TC-API-024 (BUG-ORANGEHRM-002, local only) and TC-API-025 (BUG-ORANGEHRM-001) stay marked as strict `xfail` until the defects are fixed.
- **Not run:** TC-LOGIN-004 and TC-PIM-003.
- **Not verified:** 12 scenarios, listed below. The automated tests linked to them pass, but that doesn't prove these scenarios.

| Scenario | Not yet checked |
|---|---|
| TS-LOGIN-005 | The password is masked |
| TS-DASH-002 | Dashboard widgets are visible |
| TS-PIM-006, TS-PIM-007, TS-PIM-008 | Employee search by name, by ID and with no match, through the browser |
| TS-LEAVE-002 | Leave options are visible |
| TS-LEAVE-005, TS-LEAVE-006 | Leave type and leave date are required |
| TS-UI-001, TS-UI-002, TS-UI-003 | Layout, alignment and readability, which need a person to review the screenshots |
| TS-LOGOUT-004 | The browser's Back button doesn't expose data after logout |

See the [test execution summary](../test-execution/test-execution-summary.md) for the full results, and the [test knowledge base](../knowledge-base/README.md) for what each test does and doesn't prove.

---

## Coverage Summary

| Coverage Area | Count |
|---|---:|
| Requirements Covered | 31 |
| Test Scenarios Mapped | 62 |
| Detailed Test Cases Created | 67 |
| Future Test Cases Identified | 0 |
| Screenshot Evidence Required | Yes |

---

## Traceability Status Definitions

| Status | Meaning |
|---|---|
| Not Run | Test has not been executed. |
| Pass | Test executed and actual result matched expected result. |
| Not Verified | A related test ran, but it doesn't check this scenario's expected result. |
| Fail | Test executed and actual result did not match expected result. |
| Blocked | Test could not be executed due to environment, access, data, or dependency issue. |
| Deferred | Test is intentionally postponed to a later cycle. |

---

## Maintenance Notes

- Update this matrix when new requirements are added.
- Update the Status column after test execution.
- Add defect IDs when failures are reported.
- Add screenshot file names or links when evidence is captured.
