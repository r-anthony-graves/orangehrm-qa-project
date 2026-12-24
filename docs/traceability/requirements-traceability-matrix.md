# OrangeHRM Requirements Traceability Matrix

## Document Purpose

This traceability matrix connects requirements to test scenarios, test cases, priority, and evidence. It supports coverage analysis and helps confirm that each requirement has at least one related test.

Last full run: 2026-12-17. All 546 automated results were as expected: 532 passed and 14 were expected failures from known defects (see [Latest Results](#latest-results)). Rows marked **Pass** are backed by an automated test in `tests/`. Rows marked **Not Verified** have a test that opens the screen or captures a screenshot, but doesn't check the scenario itself. Rows marked **Fail** have an open defect.

---

| Requirement ID | Requirement Name | Epic | Priority | Scenario ID | Test Case ID | Evidence Required | Status |
|---|---|---|---|---|---|---|---|
| REQ-1.1 | Valid User Login | Epic 1 Login and Authentication | High | TS-LOGIN-001 | TC-LOGIN-001 | Screenshot | Pass |
| REQ-1.2 | Invalid Login Error | Epic 1 Login and Authentication | High | TS-LOGIN-002 | TC-LOGIN-002 | Screenshot | Pass |
| REQ-1.3 | Required Login Fields | Epic 1 Login and Authentication | High | TS-LOGIN-003 | TC-LOGIN-003 | Screenshot | Pass |
| REQ-1.3 | Required Login Fields | Epic 1 Login and Authentication | High | TS-LOGIN-004 | TC-LOGIN-004, TC-SITE-002 | Screenshot | Pass |
| REQ-1.2 | Password Masking | Epic 1 Login and Authentication | High | TS-LOGIN-005 | TC-LOGIN-002, TC-SITE-001 | Screenshot | Pass |
| REQ-1.4 | Password Recovery and Change | Epic 1 Login and Authentication | High | TS-LOGIN-006 | TC-SITE-003 to TC-SITE-005 | Test report | Pass |
| REQ-2.1 | Dashboard Loads After Login | Epic 2 Dashboard Navigation | High | TS-DASH-001 | TC-DASH-001 | Screenshot | Pass |
| REQ-2.1 | Dashboard Widgets Visible | Epic 2 Dashboard Navigation | Medium | TS-DASH-002 | TC-DASH-001, TC-SITE-006 | Screenshot | Pass |
| REQ-2.1 | Navigation Menu Visible | Epic 2 Dashboard Navigation | High | TS-DASH-003 | TC-DASH-001 | Screenshot | Pass |
| REQ-2.2 | Navigation Menu Access | Epic 2 Dashboard Navigation | High | TS-DASH-004 | TC-DASH-002 | Screenshot | Pass |
| REQ-2.3 | Shortcuts and Menu Search | Epic 2 Dashboard Navigation | Low | TS-DASH-005 | TC-SITE-007 to TC-SITE-009 | Test report | Pass |
| REQ-3.1 | Add New Employee | Epic 3 PIM | High | TS-PIM-001 | TC-PIM-001, TC-SITE-011, TC-SITE-012, TC-SITE-013 | Screenshot | Pass |
| REQ-3.1 | Add Employee Page Access | Epic 3 PIM | High | TS-PIM-002 | TC-PIM-002 | Screenshot | Pass |
| REQ-3.1 | Add Employee With Required Fields | Epic 3 PIM | High | TS-PIM-003 | TC-PIM-003, TC-SITE-010 | Screenshot | Pass |
| REQ-3.2 | Required Employee Fields | Epic 3 PIM | High | TS-PIM-004 | TC-PIM-004, TC-SITE-014, TC-SITE-015 | Screenshot | Pass |
| REQ-3.2 | Required Employee Fields | Epic 3 PIM | High | TS-PIM-005 | TC-PIM-004 | Screenshot | Pass |
| REQ-3.3 | Search Employee by Name | Epic 3 PIM | High | TS-PIM-006 | TC-PIM-005, TC-SITE-016 | Screenshot | Pass |
| REQ-3.3 | Search Employee by ID | Epic 3 PIM | Medium | TS-PIM-007 | TC-PIM-005, TC-SITE-016 | Screenshot | Pass |
| REQ-3.3 | No Records Search Message | Epic 3 PIM | Medium | TS-PIM-008 | TC-PIM-005, TC-SITE-017 | Screenshot | Pass |
| REQ-3.4 | Edit Employee Information | Epic 3 PIM | Medium | TS-PIM-009 | TC-PIM-006 | Screenshot | Pass |
| REQ-3.4 | Save Employee Updates | Epic 3 PIM | Medium | TS-PIM-010 | TC-PIM-007 | Screenshot | Pass |
| REQ-3.5 | Employee Profile Records | Epic 3 PIM | High | TS-PIM-011 | TC-SITE-018, TC-SITE-021, TC-SITE-022, TC-SITE-023, TC-SITE-024, TC-SITE-025, TC-SITE-026, TC-SITE-027, TC-SITE-028 | Test report | Pass |
| REQ-3.5 | Education records can be deleted | Epic 3 PIM | High | TS-PIM-011 | TC-SITE-019 | Test report | Fail (BUG-ORANGEHRM-003) |
| REQ-3.5 | A membership without an amount can be edited | Epic 3 PIM | High | TS-PIM-011 | TC-SITE-020 | Test report | Fail (BUG-ORANGEHRM-004) |
| REQ-3.6 | Ending Employment and Deleting Employees | Epic 3 PIM | High | TS-PIM-012 | TC-SITE-029 to TC-SITE-031 | Test report | Pass |
| REQ-3.7 | Employee Reports | Epic 3 PIM | Medium | TS-PIM-013 | TC-SITE-032 | Test report | Pass |
| REQ-4.1 | View System Users | Epic 4 Admin User Management | High | TS-ADMIN-001 | TC-ADMIN-001 | Screenshot | Pass |
| REQ-4.1 | System Users List | Epic 4 Admin User Management | High | TS-ADMIN-002 | TC-ADMIN-002 | Screenshot | Pass |
| REQ-4.1 | Search/Filter System Users | Epic 4 Admin User Management | Medium | TS-ADMIN-003 | TC-ADMIN-004 | Screenshot | Pass |
| REQ-4.2 | Add System User | Epic 4 Admin User Management | High | TS-ADMIN-004 | TC-ADMIN-005 | Screenshot | Pass |
| REQ-4.2 | Create System User | Epic 4 Admin User Management | High | TS-ADMIN-005 | TC-ADMIN-006 | Screenshot | Pass |
| REQ-4.3 | Required Fields for New User | Epic 4 Admin User Management | High | TS-ADMIN-006 | TC-ADMIN-003, TC-SITE-033, TC-SITE-034 | Screenshot | Pass |
| REQ-4.3 | Password Mismatch Validation | Epic 4 Admin User Management | High | TS-ADMIN-007 | TC-ADMIN-007 | Screenshot | Pass |
| REQ-4.4 | Disable and Delete System Users | Epic 4 Admin User Management | High | TS-ADMIN-008 | TC-SITE-035, TC-SITE-036 | Test report | Pass |
| REQ-4.5 | Shared Lists | Epic 4 Admin User Management | Medium | TS-ADMIN-009 | TC-SITE-037 to TC-SITE-043 | Test report | Pass |
| REQ-4.6 | Organization and System Settings | Epic 4 Admin User Management | Medium | TS-ADMIN-010 | TC-SITE-044, TC-SITE-046, TC-SITE-047, TC-SITE-048, TC-SITE-049, TC-SITE-050, TC-SITE-051, TC-SITE-052, TC-SITE-053 | Test report | Pass |
| REQ-4.6 | A unit with only a name can be edited | Epic 4 Admin User Management | Medium | TS-ADMIN-010 | TC-SITE-045 | Test report | Fail (BUG-ORANGEHRM-005) |
| REQ-5.1 | View Leave Module | Epic 5 Leave Management | High | TS-LEAVE-001 | TC-LEAVE-001 | Screenshot | Pass |
| REQ-5.1 | Leave Options Visible | Epic 5 Leave Management | Medium | TS-LEAVE-002 | TC-LEAVE-001, TC-SITE-054 | Screenshot | Pass |
| REQ-5.2 | Apply for Leave | Epic 5 Leave Management | High | TS-LEAVE-003 | TC-LEAVE-003, TC-SITE-055, TC-SITE-056, TC-SITE-057 | Screenshot | Pass |
| REQ-5.2 | Submit Leave Request | Epic 5 Leave Management | High | TS-LEAVE-004 | TC-LEAVE-004 | Screenshot | Pass |
| REQ-5.3 | Required Leave Fields | Epic 5 Leave Management | High | TS-LEAVE-005 | TC-LEAVE-002, TC-SITE-058 | Screenshot | Pass |
| REQ-5.3 | Required Leave Date | Epic 5 Leave Management | High | TS-LEAVE-006 | TC-LEAVE-002, TC-SITE-058 | Screenshot | Pass |
| REQ-5.4 | Approve Leave Request | Epic 5 Leave Management | High | TS-LEAVE-007 | TC-LEAVE-005 | Screenshot | Pass |
| REQ-5.5 | Reject, Cancel and Assign Leave | Epic 5 Leave Management | High | TS-LEAVE-009 | TC-SITE-059 to TC-SITE-061 | Test report | Pass |
| REQ-5.6 | Leave Entitlements, Reports and Settings | Epic 5 Leave Management | High | TS-LEAVE-010 | TC-SITE-062 to TC-SITE-065 | Test report | Pass |
| REQ-6.1 | View Recruitment Candidates | Epic 6 Recruitment | Medium | TS-REC-001 | TC-REC-001 | Screenshot | Pass |
| REQ-6.1 | Candidate Records Page Loads | Epic 6 Recruitment | Medium | TS-REC-002 | TC-REC-001 | Screenshot | Pass |
| REQ-6.1 | Search/Filter Candidates | Epic 6 Recruitment | Medium | TS-REC-003 | TC-REC-003 | Screenshot | Pass |
| REQ-6.2 | Add Candidate | Epic 6 Recruitment | Medium | TS-REC-004 | TC-REC-002 | Screenshot | Pass |
| REQ-6.2 | Save Candidate Record | Epic 6 Recruitment | Medium | TS-REC-005 | TC-REC-004 | Screenshot | Pass |
| REQ-6.3 | Manage Vacancies | Epic 6 Recruitment | Medium | TS-REC-006 | TC-SITE-066, TC-SITE-067 | Test report | Pass |
| REQ-6.4 | Hiring Process | Epic 6 Recruitment | High | TS-REC-007 | TC-SITE-068 to TC-SITE-071, TC-SITE-108 to TC-SITE-113 | Test report | Pass |
| REQ-6.5 | Public Job Applications | Epic 6 Recruitment | High | TS-REC-008 | TC-SITE-072 | Test report | Pass |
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
| REQ-10.2 | Back Button Does Not Expose Data | Epic 10 Logout and Session Handling | High | TS-LOGOUT-004 | TC-LOGOUT-002, TC-SITE-073 | Screenshot | Pass |
| REQ-11.1 | Authenticated API Access | Epic 11 REST API | High | TS-API-001 | TC-API-001 to TC-API-003 | Test report | Pass |
| REQ-11.2 | Consistent API Response Contract | Epic 11 REST API | Medium | TS-API-002 | TC-API-004 to TC-API-008 | Test report | Pass |
| REQ-11.3 | API Input Validation | Epic 11 REST API | High | TS-API-003 | TC-API-009 to TC-API-012, TC-API-024, TC-API-025 | Test report | Pass (defects open: BUG-ORANGEHRM-001, BUG-ORANGEHRM-002; TC-API-024/025 are strict xfail until fixed) |
| REQ-11.4 | Data Lifecycle and Integrity | Epic 11 REST API | Medium | TS-API-004 | TC-API-013 to TC-API-015 | Test report | Pass |
| REQ-11.5 | Role-Based API Access | Epic 11 REST API | High | TS-API-005 | TC-API-016 to TC-API-023 | Test report | Pass |
| REQ-12.1 | Timesheets | Epic 12 Time and Attendance | High | TS-TIME-001 | TC-SITE-074, TC-SITE-075 | Test report | Pass |
| REQ-12.2 | Projects and Activities | Epic 12 Time and Attendance | Medium | TS-TIME-002 | TC-SITE-076, TC-SITE-077, TC-SITE-114 to TC-SITE-116 | Test report | Pass |
| REQ-12.3 | Time and Attendance Reports | Epic 12 Time and Attendance | Medium | TS-TIME-003 | TC-SITE-078, TC-SITE-079, TC-SITE-117 | Test report | Pass |
| REQ-12.4 | Attendance | Epic 12 Time and Attendance | High | TS-TIME-004 | TC-SITE-080 to TC-SITE-084 | Test report | Pass |
| REQ-13.1 | Submit Expense Claims | Epic 13 Claims | High | TS-CLAIM-001 | TC-SITE-085 to TC-SITE-088 | Test report | Pass |
| REQ-13.2 | Decide and Assign Claims | Epic 13 Claims | High | TS-CLAIM-002 | TC-SITE-089, TC-SITE-090 | Test report | Pass |
| REQ-14.1 | Performance Reviews | Epic 14 Performance Management | High | TS-PERF-001 | TC-SITE-091 to TC-SITE-093, TC-SITE-118 to TC-SITE-120 | Test report | Pass |
| REQ-14.2 | Performance Trackers | Epic 14 Performance Management | Medium | TS-PERF-002 | TC-SITE-094, TC-SITE-095 | Test report | Pass |
| REQ-15.1 | Employee Directory | Epic 15 Directory and Buzz | Low | TS-DIR-001 | TC-SITE-096, TC-SITE-097 | Test report | Pass |
| REQ-15.2 | Buzz News Feed | Epic 15 Directory and Buzz | Low | TS-BUZZ-001 | TC-SITE-098, TC-SITE-099 | Test report | Pass |
| REQ-16.1 | Protected Maintenance Area | Epic 16 Maintenance | High | TS-MAINT-001 | TC-SITE-100 | Test report | Pass |
| REQ-16.2 | Purge and Export Personal Data | Epic 16 Maintenance | High | TS-MAINT-002 | TC-SITE-101 to TC-SITE-104 | Test report | Pass |
| REQ-17.1 | Every Screen Opens | Epic 17 Site-Wide Checks | High | TS-SITE-001 | TC-SITE-105 | Test report | Pass |
| REQ-17.2 | Screens Limited by Role | Epic 17 Site-Wide Checks | High | TS-SITE-002 | TC-SITE-106, TC-SITE-107, TC-SITE-121 | Test report | Pass |
| REQ-18.1 | Clicking Twice | Epic 18 Human Error | High | TS-ERR-001 | TC-ERR-002, TC-ERR-003 | Test report | Pass |
| REQ-18.1 | A double-click saves one record when nothing in it has to be unique | Epic 18 Human Error | High | TS-ERR-002 | TC-ERR-001 | Test report | Fail (BUG-ORANGEHRM-006) |
| REQ-18.2 | Typing Slips | Epic 18 Human Error | Medium | TS-ERR-003 | TC-ERR-004, TC-ERR-005, TC-ERR-007, TC-ERR-008 | Test report | Pass |
| REQ-18.2 | A birth date in the future is refused | Epic 18 Human Error | Medium | TS-ERR-004 | TC-ERR-006 | Test report | Fail (BUG-ORANGEHRM-010) |
| REQ-18.3 | Messy Text | Epic 18 Human Error | Medium | TS-ERR-005 | TC-ERR-009, TC-ERR-010, TC-ERR-012 | Test report | Pass |
| REQ-18.3 | A name with an emoji is saved or clearly refused | Epic 18 Human Error | Medium | TS-ERR-006 | TC-ERR-011 | Test report | Fail (BUG-ORANGEHRM-009) |
| REQ-18.4 | Asking for Too Much Leave | Epic 18 Human Error | High | TS-ERR-007 | TC-ERR-013, TC-ERR-014, TC-ERR-015, TC-ERR-016, TC-ERR-017, TC-ERR-018 | Test report | Pass |
| REQ-18.5 | Leaving Partway | Epic 18 Human Error | Medium | TS-ERR-008 | TC-ERR-019 | Test report | Pass |
| REQ-18.6 | Working From an Old Screen | Epic 18 Human Error | High | TS-ERR-009 | TC-ERR-020, TC-ERR-022 | Test report | Pass |
| REQ-18.6 | Saving from an old screen keeps another person's change | Epic 18 Human Error | High | TS-ERR-010 | TC-ERR-021 | Test report | Fail (BUG-ORANGEHRM-007) |
| REQ-18.7 | Choosing the Wrong Person or Record | Epic 18 Human Error | Medium | TS-ERR-011 | TC-ERR-023, TC-ERR-024, TC-ERR-025, TC-ERR-026 | Test report | Pass |
| REQ-18.8 | Choosing the Wrong File | Epic 18 Human Error | Medium | TS-ERR-012 | TC-ERR-027, TC-ERR-028, TC-ERR-029 | Test report | Pass |
| REQ-18.8 | An import reports the values it can't read | Epic 18 Human Error | Medium | TS-ERR-013 | TC-ERR-030 | Test report | Fail (BUG-ORANGEHRM-008) |
| REQ-19.1 | The Port Answers Reads Like the Original | Epic 19 OrangeHRM-Python Port | High | TS-PORT-001 | TC-PAR-001 | Test report | Pass |
| REQ-19.2 | The Port Gives Each Role the Same Access | Epic 19 OrangeHRM-Python Port | High | TS-PORT-002 | TC-PAR-002 | Test report | Pass |
| REQ-19.2 | A signed-out caller is refused alike by both apps | Epic 19 OrangeHRM-Python Port | High | TS-PORT-003 | TC-PAR-003 | Test report | Pass |
| REQ-19.3 | The Port Refuses Bad Requests the Same Way | Epic 19 OrangeHRM-Python Port | Medium | TS-PORT-004 | TC-PAR-004 | Test report | Pass |
| REQ-19.3 | An empty create is refused alike by both apps | Epic 19 OrangeHRM-Python Port | Medium | TS-PORT-005 | TC-PAR-005 | Test report | Pass |
| REQ-19.4 | The Comparison Can Fail | Epic 19 OrangeHRM-Python Port | High | TS-PORT-006 | TC-PAR-006, TC-PAR-007 | Test report | Pass |
| REQ-19.5 | The Port Meets the Same API Requirements | Epic 19 OrangeHRM-Python Port | High | TS-PORT-007 | TC-PAR-008 to TC-PAR-011 | Test report | Pass |

## Latest Results

Run on 2026-12-16, on Windows 11. The local Chromium and API tests ran again on 2026-12-17, with the same results.

| Tests | Public demo | Local OrangeHRM 5.9.1 |
|---|---|---|
| Browser, Chromium | 26 passed, 5 skipped | 31 passed |
| Browser, Firefox | 26 passed, 5 skipped | 31 passed |
| Browser, WebKit | 26 passed, 5 skipped | 31 passed |
| API (Epic 11) | 21 passed, 47 skipped, 1 expected failure | 67 passed, 2 expected failures |
| Full-site browser tests, Chromium | Not run there (they change data) | 434 passed, 12 expected failures |
| A/B parity, PHP against OrangeHRM-Python (Epic 19) | Not run there (needs both apps) | 230 passed |
| Whole suite on a fresh OrangeHRM-Python (regression baseline) | Not run there | 763 passed, 13 expected failures, 0 failed |

- **Skipped on the demo:** tests that create data or need seeded accounts run only locally. A test case can be proved by one of these tests even when a simpler check of the same screen runs on the demo. Each written test case says which target it runs against.
- **Expected failures:** TC-API-024 (BUG-ORANGEHRM-002, local only), TC-API-025 (BUG-ORANGEHRM-001), TC-SITE-019, 020 and 045 (BUG-ORANGEHRM-003 to 005), and TC-ERR-001, 006, 011, 021 and 030 (BUG-ORANGEHRM-006 to 010) stay marked as strict `xfail` until the defects are fixed.
- **Not verified:** three scenarios, listed below. The automated tests linked to them pass, but that doesn't prove these scenarios.

| Scenario | Not yet checked |
|---|---|
| TS-UI-001, TS-UI-002, TS-UI-003 | Layout, alignment and readability, which need a person to review the screenshots |

See the [test execution summary](../test-execution/test-execution-summary.md) for the full results, and the [test knowledge base](../knowledge-base/README.md) for what each test does and doesn't prove.

---

## Coverage Summary

| Coverage Area | Count |
|---|---:|
| Requirements Covered | 66 |
| Test Scenarios Mapped | 102 |
| Detailed Test Cases Created | 229 |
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
