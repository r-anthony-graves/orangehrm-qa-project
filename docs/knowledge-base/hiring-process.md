# Hiring Process

Vacancies, each step from application to hiring, the public job page, and what hiring managers and interviewers can do. Candidate search and the add form are described in [Recruitment](recruitment.md).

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

### A hiring manager and an interviewer fill a vacancy

`test_hiring_manager_and_interviewer_fill_a_vacancy` · TC-SITE-108 · REQ-6.4

- **Checks:** the hiring manager shortlists a candidate and schedules an interview. The interviewer, signed in separately, passes it. The hiring manager then offers the job and hires them, and an employee record exists.
- **Why it matters:** these two people do this work in a real company. The other hiring tests use an administrator, who is allowed to do everything.
- **Pass means:** both roles can do their part, and the handover between them works.
- **Fail means:** the failed step shows which person was stopped, and where.
- **Limits:** Neither person holds any other role. The interview date and the offer aren't checked beyond their status.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### A hiring manager sees only their own candidates

`test_hiring_manager_sees_only_their_own_candidates` · TC-SITE-109 · REQ-6.4

- **Checks:** the candidate list shows the two candidates for their vacancy. Opening the address of a candidate for someone else's vacancy is refused.
- **Why it matters:** applications are personal data.
- **Pass means:** other candidates are hidden and also blocked.
- **Fail means:** a manager can read applications that aren't theirs.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### A hiring manager adds and deletes a candidate

`test_hiring_manager_adds_and_deletes_a_candidate` · TC-SITE-110 · REQ-6.4

- **Checks:** the form offers only their own vacancy. A candidate is added to it, found in the list and deleted.
- **Why it matters:** managers often receive applications directly.
- **Pass means:** each change was stored, and only for their own vacancy.
- **Fail means:** the manager can't manage candidates, or can add them to someone else's vacancy.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### An interviewer sees only the candidates they interview

`test_interviewer_sees_only_the_candidates_they_interview` · TC-SITE-111 · REQ-6.4

- **Checks:** of two candidates for the same vacancy, only the one they interview is listed. There are no buttons to add or delete a candidate, and opening the other candidate's address is refused.
- **Why it matters:** an interviewer needs one application, not all of them.
- **Pass means:** access comes from the interview, not from the vacancy.
- **Fail means:** an interviewer can read or change more than they should.
- **Limits:** The missing buttons show what the screen offers. They don't prove the server would refuse a deletion.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### An interviewer decides only on the interview

`test_interviewer_decides_only_on_the_interview` · TC-SITE-112 · REQ-6.4

- **Checks:** the interviewer has no **Reject** button, and marks the interview as failed. The hiring manager then can't offer the job, and rejects the candidate.
- **Why it matters:** the final decision belongs to the hiring manager.
- **Pass means:** each person has only their own decision.
- **Fail means:** an interviewer can reject a candidate, or a failed interview can still lead to an offer.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Interview notes reach the hiring manager

`test_interview_notes_reach_the_hiring_manager` · TC-SITE-113 · REQ-6.4

- **Checks:** the interviewer attaches a file to the interview, and the hiring manager sees it.
- **Why it matters:** the decision depends on what the interviewer wrote.
- **Pass means:** the file is stored and shared.
- **Fail means:** notes are lost, or stay with the interviewer.
- **Limits:** It checks that the file is listed. It doesn't download it.
- **Latest result:** passed locally in Chromium (December 16, 2026).
