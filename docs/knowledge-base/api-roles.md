# API Roles and Permissions

These tests sign in as different kinds of user and check both sides of each permission: what they can reach, and what they must be refused. This protects personal data such as reviews and job applications.

They need accounts created by the [seed script](../database/seed-data.md), so they run only against a local OrangeHRM.

Source: [`test_api_roles.py`](../../tests/api/test_api_roles.py) · [All pages](README.md)

### Each role gets the right access

`test_role_access_matrix` · runs 30 times · TC-API-016 · REQ-11.5

- **Checks:** 30 combinations of user and endpoint. Allowed requests return 200, and the rest return 403 (forbidden).

  | User | User accounts | Manage reviews | Vacancies | Candidates | Employee reviews |
  |---|---|---|---|---|---|
  | Administrator | Allowed | Allowed | – | – | – |
  | Employee | Refused | Refused | Refused | Refused | Refused |
  | Supervisor | Refused | Refused | Refused | Refused | Allowed |
  | Project administrator | Refused | Refused | Refused | Refused | – |
  | Hiring manager | Refused | Refused | Allowed | Allowed | – |
  | Interviewer | Refused | Refused | Allowed | Allowed | Refused |
  | Reviewer | Refused | Refused | Refused | Refused | Allowed |

  A dash means the combination isn't tested.

- **Why it matters:** a permission mistake can go unnoticed, because the people with too much access rarely report it.
- **Pass means:** every combination tested matched the role's purpose.
- **Fail means:** 200 instead of 403 means someone can see too much, which is the serious case. 403 instead of 200 means someone can't do their job. The name of the failed case shows the user and endpoint.
- **Limits:** it covers reading, not changing data. It also shows whether a list can be opened, not which records are in it. The tests below check that for some roles.
- **Latest result:** passed locally (December 16, 2026), skipped on the public demo.

### An employee can't list other employees

`test_ess_user_cannot_see_other_employees` · TC-API-017 · REQ-11.5

- **Checks:** for an ordinary employee, the employee list is empty.
- **Why it matters:** staff shouldn't be able to download everyone's records.
- **Pass means:** no employees were returned.
- **Fail means:** an ordinary account can see colleagues' records.
- **Latest result:** passed locally (December 16, 2026), skipped on the public demo.

### A supervisor sees only their team

`test_supervisor_sees_only_their_team` · TC-API-018 · REQ-11.5

- **Checks:** a supervisor's employee list contains exactly their four direct reports.
- **Why it matters:** managing one team shouldn't give access to the rest of the company.
- **Pass means:** nobody was missing, and nobody extra was included.
- **Fail means:** the list is too wide or too narrow, or the seed data was changed.
- **Latest result:** passed locally (December 16, 2026), skipped on the public demo.

### An interviewer sees only their candidate

`test_interviewer_sees_only_the_candidate_they_interview` · TC-API-019 · REQ-11.5

- **Checks:** an interviewer sees only the one candidate they're due to interview.
- **Why it matters:** job applications are confidential, even inside the company.
- **Pass means:** only the assigned candidate was returned.
- **Fail means:** other applicants are visible, the assigned one is missing, or the seed data was changed.
- **Latest result:** passed locally (December 16, 2026), skipped on the public demo.

### A hiring manager sees their vacancy

`test_hiring_manager_sees_their_vacancy` · TC-API-020 · REQ-11.5

- **Checks:** the hiring manager's list includes the vacancy they're responsible for.
- **Why it matters:** they can't fill a position they can't see.
- **Pass means:** their vacancy was listed.
- **Fail means:** the hiring manager can't see their own vacancy, or the seed data was changed.
- **Limits:** it doesn't check whether other managers' vacancies are hidden.
- **Latest result:** passed locally (December 16, 2026), skipped on the public demo.

### A project administrator sees their projects

`test_project_admin_sees_the_projects_they_administer` · TC-API-021 · REQ-11.5

- **Checks:** a project administrator's list contains exactly the two projects they manage.
- **Why it matters:** they need these projects to manage time tracking.
- **Pass means:** both projects were listed, and nothing else.
- **Fail means:** a project is missing, an extra one is visible, or the seed data was changed.
- **Limits:** the seed data creates only these two projects, so this doesn't prove that other people's projects would be hidden.
- **Latest result:** passed locally (December 16, 2026), skipped on the public demo.

### A reviewer sees their assigned review

`test_reviewer_sees_the_review_assigned_to_them` · TC-API-022 · REQ-11.5

- **Checks:** a reviewer with an active performance review can see at least one review.
- **Why it matters:** a review can't be completed if the reviewer can't open it.
- **Pass means:** at least one review was returned.
- **Fail means:** the reviewer can't see their work, or the seed data was changed.
- **Limits:** it doesn't check which review was returned or whether others are hidden.
- **Latest result:** passed locally (December 16, 2026), skipped on the public demo.

### A disabled account can't sign in

`test_disabled_user_cannot_log_in` · TC-API-023 · REQ-11.5

- **Checks:** an account that has been disabled is refused at login.
- **Why it matters:** disabling the account is how access is removed when someone leaves.
- **Pass means:** the login was refused.
- **Fail means:** former staff may still be able to get in. Treat it as a security defect.
- **Limits:** it doesn't check what happens to someone who's already signed in when their account is disabled.
- **Latest result:** passed locally (December 16, 2026), skipped on the public demo.
