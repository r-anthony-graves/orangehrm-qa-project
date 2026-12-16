# Recruitment

These tests cover finding and adding job candidates, including what happens when someone enters bad data.

Source: [`test_recruitment.py`](../../tests/test_recruitment.py) · [All pages](README.md)

### Candidate search with no match, then reset

`test_candidate_search_with_no_match_then_reset` · TC-REC-003 · REQ-6.1

- **Checks:** searching for a random keyword shows "No Records Found", and **Reset** clears the keyword box.
- **Why it matters:** recruiters need to trust that an empty result means there's no match.
- **Pass means:** the search was applied, and Reset cleared the box.
- **Fail means:** the filter was ignored, the message is missing, or Reset didn't work.
- **Limits:** it doesn't check that candidates come back into the list after Reset.
- **Latest result:** passed on the public demo and locally, in Chromium, Firefox and WebKit (December 16, 2026).

### Invalid filter date is rejected

`test_invalid_filter_date_is_rejected` · TC-VAL-002 · REQ-8.2

- **Checks:** typing `not-a-date` into the application date filter shows a message asking for a valid date.
- **Why it matters:** if a bad date were ignored, people could trust results that weren't filtered the way they asked.
- **Pass means:** the error appeared.
- **Fail means:** the error is missing or its wording changed. Check the screenshot to see which.
- **Limits:** it accepts any date format in the message, because that's a site setting. The [case study](case-studies.md#a-failure-that-wasnt-a-product-bug) explains why.
- **Latest result:** passed on the public demo and locally, in Chromium, Firefox and WebKit (December 16, 2026). Earlier that day it failed on the demo, before the test was corrected.

### Invalid email is rejected

`test_add_candidate_invalid_email_is_rejected` · TC-VAL-003 · REQ-8.2

- **Checks:** entering `not-an-email` for a new candidate shows the expected email format, and **Save** doesn't leave the form.
- **Why it matters:** a candidate with an unusable email address can't be contacted.
- **Pass means:** the error appeared and the form stayed open. The email was the only invalid entry, so it's what stopped the save.
- **Fail means:** the bad address was accepted, or the wording changed.
- **Latest result:** passed on the public demo and locally, in Chromium, Firefox and WebKit (December 16, 2026).

### Cancel returns to the list

`test_cancel_add_candidate_returns_to_list_without_saving` · TC-UI-003 · REQ-9.2

- **Checks:** filling in a new candidate and choosing **Cancel** returns to the candidate list.
- **Why it matters:** people need a safe way to back out of a form.
- **Pass means:** the form closed and the candidate list opened.
- **Fail means:** Cancel did nothing or went to the wrong page.
- **Limits:** despite its name, the test doesn't search the list to prove the candidate wasn't saved.
- **Latest result:** passed on the public demo and locally, in Chromium, Firefox and WebKit (December 16, 2026).

### New candidate is saved

`test_add_candidate_saves_the_record` · TC-REC-004 · REQ-6.2

- **Checks:** saving a new candidate shows a success message, and the candidate then appears in the list.
- **Why it matters:** a lost application means a lost candidate.
- **Pass means:** the candidate was saved and is listed.
- **Fail means:** the save failed, or the new record doesn't appear.
- **Limits:** it doesn't prove that searching by name works. That box only accepts a suggested name, so the typed text is marked "Invalid" and the list isn't filtered, as the screenshot shows.
- **Latest result:** passed locally in Chromium, Firefox and WebKit (December 16, 2026), skipped on the public demo because it changes data. The test deletes the candidate afterwards.

![Candidate list with the new candidate in the first row](images/candidate-saved.png)
