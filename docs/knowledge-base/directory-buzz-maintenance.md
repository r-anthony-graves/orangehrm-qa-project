# Directory, Buzz and Maintenance

Finding colleagues, the news feed, and permanently removing personal data.

These tests run only against a local OrangeHRM with the [seed data](../database/seed-data.md). They create temporary employees and records, and delete them afterwards.

Source: [`test_people_and_posts.py`](../../tests/site/test_people_and_posts.py) · [All pages](README.md)

### The directory finds an employee

`test_directory_finds_an_employee` · TC-SITE-096 · REQ-15.1

- **Checks:** searching by name shows exactly that person.
- **Why it matters:** that's what a directory is for.
- **Pass means:** one right result.
- **Fail means:** the person is missing, or others are shown.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### The directory filters by job title

`test_directory_filters_by_job_title` · TC-SITE-097 · REQ-15.1

- **Checks:** everyone shown has the chosen title, and the number matches the API.
- **Why it matters:** it catches both missing and extra people.
- **Pass means:** the filter is exact.
- **Fail means:** people are missing or wrongly included.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### A colleague likes and comments on a post

`test_post_is_seen_liked_and_commented_on_by_a_colleague` · TC-SITE-098 · REQ-15.2

- **Checks:** one employee posts, another likes and comments, and the author sees one like and one comment.
- **Why it matters:** a news feed only works if others can see and answer.
- **Pass means:** everything reached the other person.
- **Fail means:** the failed step shows what didn't.
- **Limits:** Pictures, videos and sharing aren't covered.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Authors can edit and delete their posts

`test_post_can_be_edited_and_deleted_by_its_author` · TC-SITE-099 · REQ-15.2

- **Checks:** a post is changed and then deleted.
- **Why it matters:** people need to correct mistakes.
- **Pass means:** both changes are visible.
- **Fail means:** a post can't be corrected or removed.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Maintenance refuses a wrong password

`test_maintenance_refuses_a_wrong_password` · TC-SITE-100 · REQ-16.1

- **Checks:** a wrong password keeps the Maintenance area closed.
- **Why it matters:** this area permanently destroys data.
- **Pass means:** the area stayed closed.
- **Fail means:** an open session would be enough to purge records.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### A former employee's data can be purged

`test_former_employee_can_be_purged` · TC-SITE-101 · REQ-16.2

- **Checks:** after purging, the person's name is no longer found among current or past employees.
- **Why it matters:** privacy law can require it.
- **Pass means:** the name is gone.
- **Fail means:** personal data remains after a "purged" message.
- **Limits:** It checks the name, not every stored field. It runs only on a temporary employee.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### A current employee can't be purged

`test_current_employee_cannot_be_purged` · TC-SITE-102 · REQ-16.2

- **Checks:** someone still employed isn't offered for purging.
- **Why it matters:** purging can't be undone.
- **Pass means:** only former employees are offered.
- **Fail means:** a current employee's data could be destroyed by mistake.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Candidates' data can be purged

`test_candidates_of_a_vacancy_can_be_purged` · TC-SITE-103 · REQ-16.2

- **Checks:** purging a vacancy's candidates removes the candidate's name.
- **Why it matters:** applicants' data may only be kept for a limited time.
- **Pass means:** the name is gone.
- **Fail means:** personal data remains after a "purged" message.
- **Limits:** It runs only on a temporary vacancy.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### An employee's data can be downloaded

`test_employee_data_can_be_downloaded` · TC-SITE-104 · REQ-16.2

- **Checks:** the downloaded file contains the employee's name.
- **Why it matters:** people have the right to a copy of their data.
- **Pass means:** the file belongs to the right person.
- **Fail means:** the download fails or is for someone else.
- **Limits:** It doesn't check that the file is complete.
- **Latest result:** passed locally in Chromium (December 16, 2026).
