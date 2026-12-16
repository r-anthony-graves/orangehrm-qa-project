# Admin Users

These tests cover searching for and creating the accounts people use to sign in.

Source: [`test_admin_users.py`](../../tests/test_admin_users.py) · [All pages](README.md)

### Search users by username

`test_search_system_users_by_username` · TC-ADMIN-004 · REQ-4.1

- **Checks:** searching for the administrator's username lists that user.
- **Why it matters:** administrators need to find an account before they can change or disable it.
- **Pass means:** the user appeared in the results.
- **Fail means:** search is broken, or the configured administrator doesn't exist on that site.
- **Limits:** it doesn't check that other users were filtered out. The next test covers a search that should find nobody.
- **Latest result:** passed on the public demo and locally, in Chromium, Firefox and WebKit (December 16, 2026).

### Search with no match

`test_search_with_no_match_shows_no_records` · TC-ADMIN-004 · REQ-4.1

- **Checks:** searching for a random username that doesn't exist shows "No Records Found" and an empty list.
- **Why it matters:** leftover rows from an earlier search could lead someone to edit the wrong account.
- **Pass means:** the message appeared and no rows were left.
- **Fail means:** the filter was ignored, or old results stayed on screen.
- **Latest result:** passed on the public demo and locally, in Chromium, Firefox and WebKit (December 16, 2026).

### Reset clears the search

`test_reset_clears_the_user_search` · TC-UI-004 · REQ-9.2

- **Checks:** after a search that finds nothing, **Reset** empties the username box and brings users back into the list.
- **Why it matters:** a filter that looks cleared but is still active makes records seem to be missing.
- **Pass means:** the box was empty and at least one user was listed.
- **Fail means:** Reset didn't clear the box or didn't reload the list.
- **Limits:** it checks that rows came back, not that the full list did.
- **Latest result:** passed on the public demo and locally, in Chromium, Firefox and WebKit (December 16, 2026).

### Mismatched passwords are rejected

`test_add_user_password_mismatch_is_rejected` · TC-ADMIN-007 · REQ-4.3

- **Checks:** entering two different passwords for a new user shows "Passwords do not match", and **Save** doesn't leave the form.
- **Why it matters:** a mistyped password would lock the new user out of their account.
- **Pass means:** the error appeared and the form stayed open.
- **Fail means:** the mismatch wasn't detected, or the wording changed.
- **Limits:** the other required fields are left empty, and they would also stop the form from saving. The error message is the real proof here.
- **Latest result:** passed on the public demo and locally, in Chromium, Firefox and WebKit (December 16, 2026).

![Add User form showing Passwords do not match](images/password-mismatch.png)

### Create a user, then find them

`test_create_system_user_then_find_it` · TC-ADMIN-006 · REQ-4.2

- **Checks:** a user created through the form is returned by the API and can be found with the search.
- **Why it matters:** a page can look as if it saved when it didn't. Checking through the API confirms the account really exists.
- **Pass means:** exactly one account with that username was saved, and an administrator can find it.
- **Fail means:** the form, the save or the search is broken. The step that failed shows which.
- **Limits:** it doesn't sign in as the new user.
- **Latest result:** passed locally in Chromium, Firefox and WebKit (December 16, 2026), skipped on the public demo because it changes data. The test deletes the account afterwards.
