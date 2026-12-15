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

---

## Epic 2: Dashboard Navigation

| Scenario ID | Requirement ID | Scenario Title | Priority | Test Type |
|---|---|---|---|---|
| TS-DASH-001 | REQ-2.1 | Verify dashboard loads after successful login | High | Functional |
| TS-DASH-002 | REQ-2.1 | Verify dashboard widgets or sections are visible | Medium | UI |
| TS-DASH-003 | REQ-2.1 | Verify left navigation menu is visible | High | UI |
| TS-DASH-004 | REQ-2.2 | Verify main navigation menu items are accessible | High | Navigation |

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

---

## Epic 6: Recruitment Module

| Scenario ID | Requirement ID | Scenario Title | Priority | Test Type |
|---|---|---|---|---|
| TS-REC-001 | REQ-6.1 | Verify user can open Recruitment module | Medium | Navigation |
| TS-REC-002 | REQ-6.1 | Verify candidate records page loads without error | Medium | Functional |
| TS-REC-003 | REQ-6.1 | Verify user can search/filter candidates | Medium | Functional |
| TS-REC-004 | REQ-6.2 | Verify user can open Add Candidate page | Medium | Functional |
| TS-REC-005 | REQ-6.2 | Verify user can add candidate with required information | Medium | Functional |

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

## Scenario Summary

| Priority | Count |
|---|---:|
| High | 34 |
| Medium | 25 |
| Low | 3 |

## Notes

- High-priority scenarios should be automated first.
- Screenshots should be captured for all high-priority test scenarios.
- Defects should be linked back to Scenario ID and Requirement ID.
