# Hiring Process

Vacancies, each step from application to hiring, and the public job page. Candidate search and the add form are described in [Recruitment](recruitment.md).

These tests run only against a local OrangeHRM with the [seed data](../database/seed-data.md). They create temporary employees and records, and delete them afterwards.

Source: [`test_hiring.py`](../../tests/site/test_hiring.py) · [All pages](README.md)

### Vacancies can be maintained

`test_vacancy_can_be_added_edited_and_deleted` · TC-SITE-066 · REQ-6.3

- **Checks:** a vacancy is added, given three positions and deleted.
- **Why it matters:** hiring starts with a vacancy.
- **Pass means:** each change worked.
- **Fail means:** vacancies can't be managed.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Vacancies enforce their required fields

`test_vacancy_required_fields` · TC-SITE-067 · REQ-6.3

- **Checks:** a blank form marks the name, job title and hiring manager.
- **Why it matters:** candidates need someone responsible for them.
- **Pass means:** all three are marked.
- **Fail means:** incomplete vacancies could be saved.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### A candidate goes from application to hired

`test_candidate_goes_from_application_to_hired` · TC-SITE-068 · REQ-6.4

- **Checks:** the candidate is shortlisted, interviewed, offered the job and hired, and then exists as an employee.
- **Why it matters:** the handover from Recruitment to employee records is easy to break.
- **Pass means:** every step worked and one employee was created.
- **Fail means:** the failed step shows where hiring stops.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### A candidate can leave the process

`test_candidate_can_leave_the_process` · TC-SITE-069 · REQ-6.4

- **Checks:** a candidate is rejected, fails an interview, or declines an offer.
- **Why it matters:** most candidates aren't hired.
- **Pass means:** each ending gives the right status.
- **Fail means:** the ending named in the result doesn't work.
- **Latest result:** all 3 cases passed locally in Chromium (December 16, 2026).

### Candidate details are kept

`test_candidate_details_can_be_edited` · TC-SITE-070 · REQ-6.4

- **Checks:** a changed phone number is still there after reopening the candidate.
- **Why it matters:** recruiters need to reach people.
- **Pass means:** the change was stored.
- **Fail means:** the change was lost.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### A candidate can be found and deleted

`test_candidate_can_be_found_and_deleted` · TC-SITE-071 · REQ-6.4

- **Checks:** filtering by vacancy finds one candidate, who is then deleted.
- **Why it matters:** applicants may ask for their data to be removed.
- **Pass means:** the filter and the deletion both work.
- **Fail means:** the candidate can't be found or removed.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Anyone can apply for a published vacancy

`test_anyone_can_apply_for_a_published_vacancy` · TC-SITE-072 · REQ-6.5

- **Checks:** without signing in, a visitor finds the vacancy, uploads a resume and applies. The application then exists in Recruitment.
- **Why it matters:** it's the only part of OrangeHRM the public uses.
- **Pass means:** the application arrived.
- **Fail means:** the company loses applicants without noticing.
- **Latest result:** passed locally in Chromium (December 16, 2026).
