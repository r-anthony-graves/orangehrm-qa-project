# OrangeHRM Requirements Traceability Matrix

## Document Purpose

This traceability matrix connects requirements to test scenarios, test cases, priority, and evidence. It supports coverage analysis and helps confirm that each requirement has at least one related test.

Last automated run: 2026-06-25 — 18/18 automated tests passed (`python -m pytest`). Rows marked **Pass** are backed by an automated test case in `tests/`; rows marked **Deferred** have no automated test yet (`Future TC-...`) and are intentionally postponed.

---

| Requirement ID | Requirement Name | Epic | Priority | Scenario ID | Test Case ID | Evidence Required | Status |
|---|---|---|---|---|---|---|---|
| REQ-1.1 | Valid User Login | Epic 1 Login and Authentication | High | TS-LOGIN-001 | TC-LOGIN-001 | Screenshot | Pass |
| REQ-1.2 | Invalid Login Error | Epic 1 Login and Authentication | High | TS-LOGIN-002 | TC-LOGIN-002 | Screenshot | Pass |
| REQ-1.3 | Required Login Fields | Epic 1 Login and Authentication | High | TS-LOGIN-003 | TC-LOGIN-003 | Screenshot | Pass |
| REQ-1.3 | Required Login Fields | Epic 1 Login and Authentication | High | TS-LOGIN-004 | TC-LOGIN-004 | Screenshot | Not Run |
| REQ-1.2 | Password Masking | Epic 1 Login and Authentication | High | TS-LOGIN-005 | TC-LOGIN-002 | Screenshot | Pass |
| REQ-2.1 | Dashboard Loads After Login | Epic 2 Dashboard Navigation | High | TS-DASH-001 | TC-DASH-001 | Screenshot | Pass |
| REQ-2.1 | Dashboard Widgets Visible | Epic 2 Dashboard Navigation | Medium | TS-DASH-002 | TC-DASH-001 | Screenshot | Pass |
| REQ-2.1 | Navigation Menu Visible | Epic 2 Dashboard Navigation | High | TS-DASH-003 | TC-DASH-001 | Screenshot | Pass |
| REQ-2.2 | Navigation Menu Access | Epic 2 Dashboard Navigation | High | TS-DASH-004 | TC-DASH-002 | Screenshot | Pass |
| REQ-3.1 | Add New Employee | Epic 3 PIM | High | TS-PIM-001 | TC-PIM-001 | Screenshot | Pass |
| REQ-3.1 | Add Employee Page Access | Epic 3 PIM | High | TS-PIM-002 | TC-PIM-002 | Screenshot | Pass |
| REQ-3.1 | Add Employee With Required Fields | Epic 3 PIM | High | TS-PIM-003 | TC-PIM-003 | Screenshot | Not Run |
| REQ-3.2 | Required Employee Fields | Epic 3 PIM | High | TS-PIM-004 | TC-PIM-004 | Screenshot | Pass |
| REQ-3.2 | Required Employee Fields | Epic 3 PIM | High | TS-PIM-005 | TC-PIM-004 | Screenshot | Pass |
| REQ-3.3 | Search Employee by Name | Epic 3 PIM | High | TS-PIM-006 | TC-PIM-005 | Screenshot | Pass |
| REQ-3.3 | Search Employee by ID | Epic 3 PIM | Medium | TS-PIM-007 | TC-PIM-005 | Screenshot | Pass |
| REQ-3.3 | No Records Search Message | Epic 3 PIM | Medium | TS-PIM-008 | TC-PIM-005 | Screenshot | Pass |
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
| REQ-5.1 | Leave Options Visible | Epic 5 Leave Management | Medium | TS-LEAVE-002 | TC-LEAVE-001 | Screenshot | Pass |
| REQ-5.2 | Apply for Leave | Epic 5 Leave Management | High | TS-LEAVE-003 | TC-LEAVE-003 | Screenshot | Pass |
| REQ-5.2 | Submit Leave Request | Epic 5 Leave Management | High | TS-LEAVE-004 | TC-LEAVE-004 | Screenshot | Pass |
| REQ-5.3 | Required Leave Fields | Epic 5 Leave Management | High | TS-LEAVE-005 | TC-LEAVE-002 | Screenshot | Pass |
| REQ-5.3 | Required Leave Date | Epic 5 Leave Management | High | TS-LEAVE-006 | TC-LEAVE-002 | Screenshot | Pass |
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
| REQ-9.1 | Page Layout Consistency | Epic 9 UI and Usability | Low | TS-UI-001 | TC-UI-001 | Screenshot | Pass |
| REQ-9.1 | Button and Field Alignment | Epic 9 UI and Usability | Low | TS-UI-002 | TC-UI-001 | Screenshot | Pass |
| REQ-9.1 | Text Readability | Epic 9 UI and Usability | Low | TS-UI-003 | TC-UI-001 | Screenshot | Pass |
| REQ-9.2 | Save Button Functionality | Epic 9 UI and Usability | Medium | TS-UI-004 | TC-UI-002 | Screenshot | Pass |
| REQ-9.2 | Cancel Button Functionality | Epic 9 UI and Usability | Medium | TS-UI-005 | TC-UI-003 | Screenshot | Pass |
| REQ-9.2 | Reset Button Functionality | Epic 9 UI and Usability | Medium | TS-UI-006 | TC-UI-004 | Screenshot | Pass |
| REQ-10.1 | User Logout | Epic 10 Logout and Session Handling | High | TS-LOGOUT-001 | TC-LOGOUT-001 | Screenshot | Pass |
| REQ-10.1 | Redirect to Login After Logout | Epic 10 Logout and Session Handling | High | TS-LOGOUT-002 | TC-LOGOUT-001 | Screenshot | Pass |
| REQ-10.2 | Restricted Access After Logout | Epic 10 Logout and Session Handling | High | TS-LOGOUT-003 | TC-LOGOUT-002 | Screenshot | Pass |
| REQ-10.2 | Back Button Does Not Expose Data | Epic 10 Logout and Session Handling | High | TS-LOGOUT-004 | TC-LOGOUT-002 | Screenshot | Pass |
| REQ-11.1 | Authenticated API Access | Epic 11 REST API | High | TS-API-001 | TC-API-001 to TC-API-003 | Test report | Pass |
| REQ-11.2 | Consistent API Response Contract | Epic 11 REST API | Medium | TS-API-002 | TC-API-004 to TC-API-008 | Test report | Pass |
| REQ-11.3 | API Input Validation | Epic 11 REST API | High | TS-API-003 | TC-API-009 to TC-API-012, TC-API-024, TC-API-025 | Test report | Pass (defects open: BUG-ORANGEHRM-001, BUG-ORANGEHRM-002; TC-API-024/025 are strict xfail until fixed) |
| REQ-11.4 | Data Lifecycle and Integrity | Epic 11 REST API | Medium | TS-API-004 | TC-API-013 to TC-API-015 | Test report | Pass |
| REQ-11.5 | Role-Based API Access | Epic 11 REST API | High | TS-API-005 | TC-API-016 to TC-API-023 | Test report | Pass |

E2e tests added 2026-12-16 (Admin users, Recruitment, personal details; `tests/test_admin_users.py`, `tests/test_recruitment.py`, `tests/test_personal_details.py`), last run 2026-12-15: 13/13 `-m e2e` tests passed against a local OrangeHRM 5.9.1 (localhost:8080). Writing tests (TC-ADMIN-006, TC-REC-004, TC-MYINFO-003/TC-UI-002, TC-PIM-007) are local-only and skip against the public demo. TC-API-024/025 are strict `xfail` (expected failures) until BUG-ORANGEHRM-002/001 are fixed.

Leave workflow (TC-LEAVE-004/005), last run 2026-12-15: passed against a local instance with seed data; skipped (local-only) against the public demo.

API suite (Epic 11), last run 2026-12-15: 68/68 passed against a local instance with seed data; 22 passed and 46 skipped (local-only) against the public demo. Run with `python -m pytest -m api`.

---

## Coverage Summary

| Coverage Area | Count |
|---|---:|
| Requirements Covered | 31 |
| Test Scenarios Mapped | 62 |
| Detailed Test Cases Created | 61 |
| Future Test Cases Identified | 0 |
| Screenshot Evidence Required | Yes |

---

## Traceability Status Definitions

| Status | Meaning |
|---|---|
| Not Run | Test has not been executed. |
| Pass | Test executed and actual result matched expected result. |
| Fail | Test executed and actual result did not match expected result. |
| Blocked | Test could not be executed due to environment, access, data, or dependency issue. |
| Deferred | Test is intentionally postponed to a later cycle. |

---

## Maintenance Notes

- Update this matrix when new requirements are added.
- Update the Status column after test execution.
- Add defect IDs when failures are reported.
- Add screenshot file names or links when evidence is captured.
