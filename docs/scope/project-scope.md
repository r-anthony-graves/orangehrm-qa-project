# OrangeHRM QA Project Scope

## Purpose

This document defines the scope of the OrangeHRM QA portfolio project.

## In Scope

- Login and authentication testing
- Invalid login and required-field validation
- Dashboard loading and navigation
- PIM employee management workflows
- Admin user management workflows
- Leave module access and validation
- Recruitment module access
- My Info page access and update validation
- UI consistency checks
- Logout and restricted-access checks
- Screenshot evidence collection
- Requirements traceability
- REST API testing (authentication, response contract, validation, data integrity, role-based access); read-only on the public demo, changes and role checks on a local instance only

## Out of Scope

- Performance testing
- Security penetration testing
- Database testing
- Mobile app testing
- Paid OrangeHRM features
- Production data validation
- Permanent data changes without cleanup

## Test Approach

Testing will use a risk-based approach. High-risk workflows such as login, logout, required field validation, employee management, and admin user management receive the highest priority.

The detailed test strategy, execution approach, artifact structure, and risks are documented in:

- `docs/test-plan/orangehrm-test-plan.md`

## Test Evidence

Requirement-based screenshots and screen recordings should be saved under:

- `evidence/screenshots/<Requirement ID>/`
- `evidence/screen-recordings/`

Automation artifacts should be saved under:

- `artifacts/`

Artifact categories:

| Location | Purpose |
|---|---|
| `evidence/` | Portfolio evidence tied to requirements and test cases. |
| `artifacts/` | Automation output such as reports, test runtime files, and failure screenshots. |
