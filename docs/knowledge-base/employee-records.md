# Employee Records

Adding, finding, changing and removing employees, and every section of their profile. See also [Employees and leave](employees-and-leave.md).

These tests run only against a local OrangeHRM with the [seed data](../database/seed-data.md). They create temporary employees and records, and delete them afterwards.

Source: [`test_pim.py`](../../tests/site/test_pim.py), [`test_employee_profile.py`](../../tests/site/test_employee_profile.py) · [All pages](README.md)

### An employee changes their own password

`test_employee_changes_their_password` · TC-SITE-004 · REQ-1.4

- **Checks:** after the change, the new password signs in and the old one doesn't.
- **Why it matters:** a success message doesn't prove the old password stopped working.
- **Pass means:** the password really changed.
- **Fail means:** either the new password doesn't work or the old one still does.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Changing a password needs the current one

`test_change_password_needs_the_current_one` · TC-SITE-005 · REQ-1.4

- **Checks:** a wrong current password is refused.
- **Why it matters:** otherwise anyone at an unlocked computer could take over the account.
- **Pass means:** the change was refused.
- **Fail means:** a password could be changed without knowing the current one.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### A new employee can be added through the form

`test_add_employee_through_the_form` · TC-SITE-010 · REQ-3.1

- **Checks:** the saved employee opens on their profile and is in the employee list.
- **Why it matters:** it's the first step for every new hire.
- **Pass means:** the employee was really stored.
- **Fail means:** new employees can't be added through the browser.
- **Limits:** It covers TC-PIM-003. It checks that OrangeHRM suggests an employee ID, then uses its own, because two forms open at once are offered the same ID and the second save is refused.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### An employee can be added together with a login

`test_add_employee_with_login_details` · TC-SITE-011 · REQ-3.1

- **Checks:** the new employee can sign in with the login created on the same form.
- **Why it matters:** one form creates two records, and either could go wrong.
- **Pass means:** both records exist and belong together.
- **Fail means:** the employee or their login is missing.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Employees can be imported from a CSV file

`test_employees_can_be_imported_from_csv` · TC-SITE-012 · REQ-3.1

- **Checks:** a file based on OrangeHRM's own sample is imported, and the employee exists afterwards.
- **Why it matters:** companies moving to OrangeHRM import their staff this way.
- **Pass means:** the sample format works.
- **Fail means:** the import failed or stored nothing.
- **Limits:** It imports one person, not a large file.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Import refuses files that aren't CSV

`test_import_rejects_other_file_types` · TC-SITE-013 · REQ-3.1

- **Checks:** a text file is refused with a message.
- **Why it matters:** a wrong file should be stopped before it reaches employee data.
- **Pass means:** the file wasn't accepted.
- **Fail means:** any file type could be uploaded.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### First and last name are required

`test_add_employee_required_names` · TC-SITE-014 · REQ-3.2

- **Checks:** saving a blank form marks both names as required.
- **Why it matters:** an employee without a name can't be found or paid.
- **Pass means:** both fields are marked.
- **Fail means:** a nameless employee could be saved.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Two employees can't share an ID

`test_duplicate_employee_id_is_rejected` · TC-SITE-015 · REQ-3.2

- **Checks:** an ID that's already used is refused.
- **Why it matters:** shared IDs mix up people's records.
- **Pass means:** the form shows that the ID exists.
- **Fail means:** two people could have the same ID.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Employee search returns only matches

`test_employee_search_returns_only_matches` · TC-SITE-016 · REQ-3.3

- **Checks:** searching by name, ID, job title and supervisor shows exactly the employees the API finds.
- **Why it matters:** comparing with the API catches both missing and extra results.
- **Pass means:** the list is complete and has nothing extra.
- **Fail means:** the filter named in the result is wrong.
- **Limits:** The browser and the API share the same server, so a fault in both would be missed.
- **Latest result:** all 4 cases passed locally in Chromium (December 16, 2026).

### A search with no match says so

`test_employee_search_with_no_match` · TC-SITE-017 · REQ-3.3

- **Checks:** searching for an ID nobody has shows "No Records Found".
- **Why it matters:** an empty screen could look like an error.
- **Pass means:** the message is shown and the list is empty.
- **Fail means:** the search ignored the ID or showed nothing at all.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### An employee can be deleted

`test_employee_can_be_deleted_from_the_list` · TC-SITE-029 · REQ-3.6

- **Checks:** a deleted employee is gone from the list and from the API.
- **Why it matters:** deleted personal data must really be gone.
- **Pass means:** the record no longer exists.
- **Fail means:** the record is still there after a "deleted" message.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Several employees can be deleted at once

`test_several_employees_can_be_deleted_at_once` · TC-SITE-030 · REQ-3.6

- **Checks:** two selected employees are deleted together.
- **Why it matters:** deleting in bulk must remove exactly what was selected.
- **Pass means:** both are gone.
- **Fail means:** some of the selected records remain.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### A custom report can be defined, run and deleted

`test_employee_report_can_be_defined_run_and_deleted` · TC-SITE-032 · REQ-3.7

- **Checks:** a new report shows its chosen column when run, and can be deleted.
- **Why it matters:** HR uses these reports to answer everyday questions.
- **Pass means:** the full life of a report works.
- **Fail means:** the step that failed is shown: defining, running or deleting.
- **Limits:** It uses one column and no filters.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Profile records can be added, edited and deleted

`test_profile_record_can_be_added_edited_and_deleted` · TC-SITE-018 · REQ-3.5

- **Checks:** in ten profile sections, such as emergency contacts and work experience, a record is added, changed and deleted.
- **Why it matters:** each section has its own form and can break separately.
- **Pass means:** every section keeps its changes.
- **Fail means:** the section named in the result is broken.
- **Limits:** Deleting education records is covered separately, because it fails. See [BUG-ORANGEHRM-003](../bug-reports/BUG-ORANGEHRM-003-education-record-cannot-be-deleted.md).
- **Latest result:** all 10 cases passed locally in Chromium (December 16, 2026).

### Education records can be deleted

`test_education_can_be_deleted` · TC-SITE-019 · REQ-3.5

- **Checks:** deleting an education record from a profile succeeds.
- **Why it matters:** wrong or outdated personal data must be removable.
- **Pass means:** the defect is fixed. The test is then reported as a failure, as a reminder to remove its "expected to fail" mark.
- **Fail means:** OrangeHRM answers "Records Not Found" and the record stays. This is the current, known result.
- **Limits:** See [BUG-ORANGEHRM-003](../bug-reports/BUG-ORANGEHRM-003-education-record-cannot-be-deleted.md).
- **Latest result:** expected failure locally in Chromium (December 16, 2026), because of BUG-ORANGEHRM-003.

### A membership without an amount can be edited

`test_membership_without_an_amount_can_be_edited` · TC-SITE-020 · REQ-3.5

- **Checks:** a membership saved without its optional amount opens for editing without an error.
- **Why it matters:** leaving an optional field empty shouldn't lock the record.
- **Pass means:** the defect is fixed. The test is then reported as a failure, as a reminder to remove its "expected to fail" mark.
- **Fail means:** the empty amount shows "Should be a number" and the record can't be saved. This is the current, known result.
- **Limits:** See [BUG-ORANGEHRM-004](../bug-reports/BUG-ORANGEHRM-004-membership-without-amount-cannot-be-edited.md).
- **Latest result:** expected failure locally in Chromium (December 16, 2026), because of BUG-ORANGEHRM-004.

### Profile sections enforce their required fields

`test_profile_record_required_fields` · TC-SITE-021 · REQ-3.5

- **Checks:** saving a blank record in each of eleven forms marks its required fields.
- **Why it matters:** half-filled records are useless later.
- **Pass means:** each form stops incomplete records.
- **Fail means:** the form named in the result accepts incomplete records.
- **Latest result:** all 11 cases passed locally in Chromium (December 16, 2026).

### Contact details are kept

`test_contact_details_are_saved` · TC-SITE-022 · REQ-3.5

- **Checks:** changed contact details are still there after the page is opened again.
- **Why it matters:** HR needs them in an emergency.
- **Pass means:** the details were stored.
- **Fail means:** the change was lost.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Badly formed contact details are refused

`test_contact_details_reject_bad_values` · TC-SITE-023 · REQ-3.5

- **Checks:** an invalid phone number and email address are refused.
- **Why it matters:** a mistyped address is only noticed when it's needed.
- **Pass means:** the form explains the problem.
- **Fail means:** unusable contact details could be saved.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Job details are kept

`test_job_details_are_saved` · TC-SITE-024 · REQ-3.5

- **Checks:** a job title and joined date are still there after the page is opened again.
- **Why it matters:** reports, reviews and leave depend on them.
- **Pass means:** the details were stored.
- **Fail means:** the change was lost.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### A supervisor can be assigned and removed

`test_supervisor_can_be_assigned_and_removed` · TC-SITE-025 · REQ-3.5

- **Checks:** a supervisor is assigned, the employee appears on the supervisor's own profile, and the link can be removed.
- **Why it matters:** this link decides who approves leave, time and claims.
- **Pass means:** both changes were saved.
- **Fail means:** approvals could go to the wrong person.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Attachments survive upload and download

`test_attachment_can_be_uploaded_downloaded_and_deleted` · TC-SITE-026 · REQ-3.5

- **Checks:** a file is uploaded, downloaded with the same content, and deleted.
- **Why it matters:** a contract that can't be opened again is lost.
- **Pass means:** the content came back unchanged.
- **Fail means:** the file was damaged, lost or can't be deleted.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### A profile picture can be changed

`test_profile_picture_can_be_changed` · TC-SITE-027 · REQ-3.5

- **Checks:** the stored picture is identical to the uploaded file.
- **Why it matters:** pictures appear across the whole application.
- **Pass means:** the picture was saved.
- **Fail means:** the upload failed.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Only pictures are accepted as a profile picture

`test_profile_picture_rejects_other_file_types` · TC-SITE-028 · REQ-3.5

- **Checks:** a text file is refused.
- **Why it matters:** letting any file through is a security risk.
- **Pass means:** the file wasn't accepted.
- **Fail means:** files that aren't pictures can be uploaded.
- **Limits:** It checks the form, not a disguised file sent straight to the server.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Employment can be ended and resumed

`test_employee_can_be_terminated_and_reactivated` · TC-SITE-031 · REQ-3.6

- **Checks:** a terminated employee leaves the normal list, appears under past employees, and can be reactivated.
- **Why it matters:** people leave, and sometimes return.
- **Pass means:** both changes were saved.
- **Fail means:** employment status can't be changed reliably.
- **Latest result:** passed locally in Chromium (December 16, 2026).
