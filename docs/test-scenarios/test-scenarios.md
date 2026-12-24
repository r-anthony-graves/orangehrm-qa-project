# OrangeHRM Test Scenarios

## Document Purpose

This file contains high-level test scenarios derived from the OrangeHRM QA Portfolio Requirements document. Each scenario represents a user workflow or validation area that should be tested manually and/or automated.

---

## Epic 1: User Login and Authentication

| Scenario ID | Requirement ID | Scenario Title | Priority | Test Type |
|---|---|---|---|---|
| TS-LOGIN-001 | REQ-1.1 | Verify valid user login with correct username and password | High | Functional |
| TS-LOGIN-002 | REQ-1.2 | Verify invalid login error with incorrect credentials | High | Negative |
| TS-LOGIN-003 | REQ-1.3 | Verify username is required before login | High | Validation |
| TS-LOGIN-004 | REQ-1.3 | Verify password is required before login | High | Validation |
| TS-LOGIN-005 | REQ-1.2 | Verify password input is masked | High | Security/UI |
| TS-LOGIN-006 | REQ-1.4 | Verify: Users shall be able to change their own password and open the password reset page. | High | Functional |

---

## Epic 2: Dashboard Navigation

| Scenario ID | Requirement ID | Scenario Title | Priority | Test Type |
|---|---|---|---|---|
| TS-DASH-001 | REQ-2.1 | Verify dashboard loads after successful login | High | Functional |
| TS-DASH-002 | REQ-2.1 | Verify dashboard widgets or sections are visible | Medium | UI |
| TS-DASH-003 | REQ-2.1 | Verify left navigation menu is visible | High | UI |
| TS-DASH-004 | REQ-2.2 | Verify main navigation menu items are accessible | High | Navigation |
| TS-DASH-005 | REQ-2.3 | Verify: The dashboard shortcuts, menu search and About window shall work as labelled. | Low | Functional |

---

## Epic 3: Employee Management — PIM Module

| Scenario ID | Requirement ID | Scenario Title | Priority | Test Type |
|---|---|---|---|---|
| TS-PIM-001 | REQ-3.1 | Verify user can open the PIM module | High | Navigation |
| TS-PIM-002 | REQ-3.1 | Verify user can open Add Employee page | High | Functional |
| TS-PIM-003 | REQ-3.1 | Verify user can add a new employee with required fields | High | Functional |
| TS-PIM-004 | REQ-3.2 | Verify first name is required when adding employee | High | Validation |
| TS-PIM-005 | REQ-3.2 | Verify last name is required when adding employee | High | Validation |
| TS-PIM-006 | REQ-3.3 | Verify user can search employee by name | High | Functional |
| TS-PIM-007 | REQ-3.3 | Verify user can search employee by employee ID | Medium | Functional |
| TS-PIM-008 | REQ-3.3 | Verify no-records message displays for unmatched search | Medium | Negative |
| TS-PIM-009 | REQ-3.4 | Verify authorized user can open employee profile | Medium | Functional |
| TS-PIM-010 | REQ-3.4 | Verify authorized user can edit employee information | Medium | Functional |
| TS-PIM-011 | REQ-3.5 | Verify: Authorized users shall be able to maintain every section of an employee's profile. | High | Functional |
| TS-PIM-012 | REQ-3.6 | Verify: Authorized users shall be able to terminate, reactivate and delete employees. | High | Functional |
| TS-PIM-013 | REQ-3.7 | Verify: Authorized users shall be able to define, run and delete employee reports. | Medium | Functional |

---

## Epic 4: Admin User Management

| Scenario ID | Requirement ID | Scenario Title | Priority | Test Type |
|---|---|---|---|---|
| TS-ADMIN-001 | REQ-4.1 | Verify admin user can open Admin module | High | Navigation |
| TS-ADMIN-002 | REQ-4.1 | Verify system users list is displayed | High | Functional |
| TS-ADMIN-003 | REQ-4.1 | Verify admin can search/filter system users | Medium | Functional |
| TS-ADMIN-004 | REQ-4.2 | Verify admin can open Add User page | High | Functional |
| TS-ADMIN-005 | REQ-4.2 | Verify admin can create a new system user with valid data | High | Functional |
| TS-ADMIN-006 | REQ-4.3 | Verify required fields display validation messages on Add User page | High | Validation |
| TS-ADMIN-007 | REQ-4.3 | Verify password mismatch displays an error | High | Validation |
| TS-ADMIN-008 | REQ-4.4 | Verify: Admin users shall be able to withdraw a user's access. | High | Functional |
| TS-ADMIN-009 | REQ-4.5 | Verify: Authorized users shall be able to maintain the lists used across OrangeHRM, such as job titles, leave types and locations. | Medium | Functional |
| TS-ADMIN-010 | REQ-4.6 | Verify: Admin users shall be able to maintain the organization's details and system settings. | Medium | Functional |

---

## Epic 5: Leave Management

| Scenario ID | Requirement ID | Scenario Title | Priority | Test Type |
|---|---|---|---|---|
| TS-LEAVE-001 | REQ-5.1 | Verify user can open Leave module | High | Navigation |
| TS-LEAVE-002 | REQ-5.1 | Verify Leave page displays available options | Medium | UI |
| TS-LEAVE-003 | REQ-5.2 | Verify eligible user can open Apply Leave page | Medium | Functional |
| TS-LEAVE-004 | REQ-5.2 | Verify eligible user can submit a leave request | High | Functional |
| TS-LEAVE-005 | REQ-5.3 | Verify leave type is required | High | Validation |
| TS-LEAVE-006 | REQ-5.3 | Verify leave date is required | High | Validation |
| TS-LEAVE-007 | REQ-5.4 | Verify supervisor can approve a direct report's leave request | High | End-to-end |
| TS-LEAVE-009 | REQ-5.5 | Verify: Leave shall be rejected, cancelled or assigned by the people allowed to do so. | High | Functional |
| TS-LEAVE-010 | REQ-5.6 | Verify: Authorized users shall be able to manage entitlements and see leave balances. | High | Functional |

---

## Epic 6: Recruitment Module

| Scenario ID | Requirement ID | Scenario Title | Priority | Test Type |
|---|---|---|---|---|
| TS-REC-001 | REQ-6.1 | Verify user can open Recruitment module | Medium | Navigation |
| TS-REC-002 | REQ-6.1 | Verify candidate records page loads without error | Medium | Functional |
| TS-REC-003 | REQ-6.1 | Verify user can search/filter candidates | Medium | Functional |
| TS-REC-004 | REQ-6.2 | Verify user can open Add Candidate page | Medium | Functional |
| TS-REC-005 | REQ-6.2 | Verify user can add candidate with required information | Medium | Functional |
| TS-REC-006 | REQ-6.3 | Verify: Authorized users shall be able to add, edit and delete vacancies. | Medium | Functional |
| TS-REC-007 | REQ-6.4 | Verify: Recruiters shall be able to take a candidate from application to a final decision. | High | Functional |
| TS-REC-008 | REQ-6.5 | Verify: Anyone shall be able to apply for a published vacancy without signing in. | High | Functional |

---

## Epic 7: My Info Module

| Scenario ID | Requirement ID | Scenario Title | Priority | Test Type |
|---|---|---|---|---|
| TS-MYINFO-001 | REQ-7.1 | Verify user can open My Info module | Medium | Navigation |
| TS-MYINFO-002 | REQ-7.1 | Verify personal information is displayed clearly | Medium | UI |
| TS-MYINFO-003 | REQ-7.2 | Verify user can edit available personal information fields | Medium | Functional |
| TS-MYINFO-004 | REQ-7.2 | Verify updated personal information remains after saving | Medium | Functional |

---

## Epic 8: Validation and Error Handling

| Scenario ID | Requirement ID | Scenario Title | Priority | Test Type |
|---|---|---|---|---|
| TS-VAL-001 | REQ-8.1 | Verify required field validation messages display near related fields | High | Validation |
| TS-VAL-002 | REQ-8.1 | Verify incomplete forms cannot be saved | High | Validation |
| TS-VAL-003 | REQ-8.2 | Verify date fields reject invalid dates | Medium | Negative |
| TS-VAL-004 | REQ-8.2 | Verify email fields reject invalid email format where applicable | Medium | Negative |
| TS-VAL-005 | REQ-8.2 | Verify password rules are enforced where applicable | Medium | Validation |

---

## Epic 9: User Interface and Usability

| Scenario ID | Requirement ID | Scenario Title | Priority | Test Type |
|---|---|---|---|---|
| TS-UI-001 | REQ-9.1 | Verify navigation layout remains consistent across modules | Low | UI |
| TS-UI-002 | REQ-9.1 | Verify buttons and fields are aligned properly | Low | UI |
| TS-UI-003 | REQ-9.1 | Verify text is readable across tested pages | Low | UI |
| TS-UI-004 | REQ-9.2 | Verify Save buttons perform expected actions | Medium | Functional |
| TS-UI-005 | REQ-9.2 | Verify Cancel buttons return or cancel correctly | Medium | Functional |
| TS-UI-006 | REQ-9.2 | Verify Reset buttons clear filters where available | Medium | Functional |

---

## Epic 10: Logout and Session Handling

| Scenario ID | Requirement ID | Scenario Title | Priority | Test Type |
|---|---|---|---|---|
| TS-LOGOUT-001 | REQ-10.1 | Verify user can log out successfully | High | Functional |
| TS-LOGOUT-002 | REQ-10.1 | Verify user is redirected to login page after logout | High | Functional |
| TS-LOGOUT-003 | REQ-10.2 | Verify protected pages cannot be accessed after logout | High | Security/Session |
| TS-LOGOUT-004 | REQ-10.2 | Verify browser back button does not expose protected user data after logout | High | Security/Session |

---

## Epic 11: REST API

| Scenario ID | Requirement ID | Scenario Title | Priority | Test Type |
|---|---|---|---|---|
| TS-API-001 | REQ-11.1 | Verify the API rejects unauthenticated and invalid-credential access | High | Security/Negative |
| TS-API-002 | REQ-11.2 | Verify list endpoints return a consistent contract, pagination and filtering | Medium | Functional |
| TS-API-003 | REQ-11.3 | Verify invalid API input is rejected with an error naming the bad field | High | Validation/Negative |
| TS-API-004 | REQ-11.4 | Verify create, read, update and delete keep data consistent and enforce uniqueness | Medium | Functional |
| TS-API-005 | REQ-11.5 | Verify each user role can reach only the API data its role allows | High | Security |

---

## Epic 12: Time and Attendance

| Scenario ID | Requirement ID | Scenario Title | Priority | Test Type |
|---|---|---|---|---|
| TS-TIME-001 | REQ-12.1 | Verify: Employees shall be able to submit timesheets for their supervisor's decision. | High | Functional |
| TS-TIME-002 | REQ-12.2 | Verify: Authorized users shall be able to maintain projects and their activities. | Medium | Functional |
| TS-TIME-003 | REQ-12.3 | Verify: Reports shall show the hours that were recorded. | Medium | Functional |
| TS-TIME-004 | REQ-12.4 | Verify: Employees shall be able to punch in and out, and authorized users to view and correct the records. | High | Functional |

---

## Epic 13: Claims

| Scenario ID | Requirement ID | Scenario Title | Priority | Test Type |
|---|---|---|---|---|
| TS-CLAIM-001 | REQ-13.1 | Verify: Employees shall be able to create claims, record expenses and cancel a claim. | High | Functional |
| TS-CLAIM-002 | REQ-13.2 | Verify: Supervisors shall decide on claims, and administrators shall be able to create them for employees. | High | Functional |

---

## Epic 14: Performance Management

| Scenario ID | Requirement ID | Scenario Title | Priority | Test Type |
|---|---|---|---|---|
| TS-PERF-001 | REQ-14.1 | Verify: Administrators shall be able to start reviews that the employee and their supervisor complete. | High | Functional |
| TS-PERF-002 | REQ-14.2 | Verify: Reviewers shall be able to log notes about an employee's performance over time. | Medium | Functional |

---

## Epic 15: Directory and Buzz

| Scenario ID | Requirement ID | Scenario Title | Priority | Test Type |
|---|---|---|---|---|
| TS-DIR-001 | REQ-15.1 | Verify: Users shall be able to find colleagues in the directory. | Low | Functional |
| TS-BUZZ-001 | REQ-15.2 | Verify: Users shall be able to post, like and comment in Buzz. | Low | Functional |

---

## Epic 16: Maintenance

| Scenario ID | Requirement ID | Scenario Title | Priority | Test Type |
|---|---|---|---|---|
| TS-MAINT-001 | REQ-16.1 | Verify: Maintenance shall ask for the administrator's password again. | High | Functional |
| TS-MAINT-002 | REQ-16.2 | Verify: Administrators shall be able to purge and export personal data. | High | Functional |

---

## Epic 17: Site-Wide Checks

| Scenario ID | Requirement ID | Scenario Title | Priority | Test Type |
|---|---|---|---|---|
| TS-SITE-001 | REQ-17.1 | Verify: Every screen shall open without an error. | High | Functional |
| TS-SITE-002 | REQ-17.2 | Verify: Employees shall not be able to see or open administrator screens. | High | Functional |

---

## Epic 18: Human Error

| Scenario ID | Requirement ID | Scenario Title | Priority | Test Type |
|---|---|---|---|---|
| TS-ERR-001 | REQ-18.1 | Verify: A double-click saves one employee with an ID, and books leave once. | High | Negative |
| TS-ERR-002 | REQ-18.1 | Verify: A double-click saves one record when nothing in it has to be unique. | High | Negative |
| TS-ERR-003 | REQ-18.2 | Verify: Impossible hours, amounts and entitlements are refused. | Medium | Boundary |
| TS-ERR-004 | REQ-18.2 | Verify: A birth date in the future is refused. | Medium | Negative |
| TS-ERR-005 | REQ-18.3 | Verify: Names in any language, HTML and stray spaces are handled. | Medium | Functional |
| TS-ERR-006 | REQ-18.3 | Verify: A name with an emoji is saved or clearly refused. | Medium | Negative |
| TS-ERR-007 | REQ-18.4 | Verify: Leave is counted in working days and limited to the balance. | High | Functional |
| TS-ERR-008 | REQ-18.5 | Verify: An unfinished form saves nothing. | Medium | Negative |
| TS-ERR-009 | REQ-18.6 | Verify: Cancelled leave and disabled accounts are caught on an old screen. | High | Negative |
| TS-ERR-010 | REQ-18.6 | Verify: Saving from an old screen keeps another person's change. | High | Negative |
| TS-ERR-011 | REQ-18.7 | Verify: Choices that contradict existing records aren't possible. | Medium | Negative |
| TS-ERR-012 | REQ-18.8 | Verify: An import refuses bad rows, repeated people and incomplete files. | Medium | Negative |
| TS-ERR-013 | REQ-18.8 | Verify: An import reports the values it can't read. | Medium | Negative |

---

## Scenario Summary

| Priority | Count |
|---|---:|
| High | 56 |
| Medium | 40 |
| Low | 6 |

## Notes

- High-priority scenarios should be automated first.
- Screenshots should be captured for all high-priority test scenarios.
- Defects should be linked back to Scenario ID and Requirement ID.

---

## Epic 19: OrangeHRM-Python Port

| Scenario ID | Requirement ID | Scenario Title | Priority | Test Type |
|---|---|---|---|---|
| TS-PORT-001 | REQ-19.1 | Verify: The port answers every read like the original. | High | Functional |
| TS-PORT-002 | REQ-19.2 | Verify: Each role gets the same access on both apps. | High | Security |
| TS-PORT-003 | REQ-19.2 | Verify: A signed-out caller is refused alike by both apps. | High | Security |
| TS-PORT-004 | REQ-19.3 | Verify: A missing record is refused alike by both apps. | Medium | Negative |
| TS-PORT-005 | REQ-19.3 | Verify: An empty create is refused alike by both apps. | Medium | Negative |
| TS-PORT-006 | REQ-19.4 | Verify: The comparison reports real differences and ignores data. | High | Functional |
| TS-PORT-007 | REQ-19.5 | Verify: The port passes the REST API tests on its own. | High | Functional |
