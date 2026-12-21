# Shared Lists and Settings

The lists that other screens choose from, such as job titles, and the settings that apply to everyone. Tests that change a shared setting put it back afterwards.

These tests run only against a local OrangeHRM with the [seed data](../database/seed-data.md). They create temporary employees and records, and delete them afterwards.

Source: [`test_records.py`](../../tests/site/test_records.py), [`test_admin_settings.py`](../../tests/site/test_admin_settings.py) · [All pages](README.md)

### Every shared list can be maintained

`test_record_can_be_added_edited_and_deleted` · TC-SITE-037 · REQ-4.5

- **Checks:** in 23 lists, such as job titles, leave types and holidays, an item is added, changed and deleted.
- **Why it matters:** other screens offer these items as choices.
- **Pass means:** every list keeps its changes.
- **Fail means:** the list named in the result is broken.
- **Latest result:** all 23 cases passed locally in Chromium (December 16, 2026).

### Cancelling a deletion keeps the item

`test_deleting_a_record_can_be_cancelled` · TC-SITE-038 · REQ-4.5

- **Checks:** choosing "No, Cancel" leaves the item in place.
- **Why it matters:** the question is the last protection against a wrong click.
- **Pass means:** nothing was deleted.
- **Fail means:** items disappear even when the user cancels.
- **Latest result:** all 23 cases passed locally in Chromium (December 16, 2026).

### Shared lists enforce their required fields

`test_record_required_fields` · TC-SITE-039 · REQ-4.5

- **Checks:** saving a blank form marks every required field.
- **Why it matters:** a nameless item would show up as an empty choice elsewhere.
- **Pass means:** incomplete items are stopped.
- **Fail means:** the list named in the result accepts incomplete items.
- **Latest result:** all 23 cases passed locally in Chromium (December 16, 2026).

### Names that are too long are refused

`test_record_name_has_a_length_limit` · TC-SITE-040 · REQ-4.5

- **Checks:** a name over the limit is refused with a message.
- **Why it matters:** without a limit, text could be cut off without warning.
- **Pass means:** the limit is enforced.
- **Fail means:** a name that's too long is accepted or fails without explanation.
- **Latest result:** all 23 cases passed locally in Chromium (December 16, 2026).

### Duplicate items are refused

`test_duplicate_record_is_rejected` · TC-SITE-041 · REQ-4.5

- **Checks:** adding an item that already exists is refused. It waits until the server has answered every save, then counts what was stored, so a duplicate saved late is still caught.
- **Why it matters:** nobody could tell two identical choices apart.
- **Pass means:** names stay unique.
- **Fail means:** the list named in the result allows duplicates.
- **Limits:** it compares names, or dates for holidays. Lists that allow duplicates, such as KPIs, are left out.
- **Latest result:** all 22 cases passed locally in Chromium (December 16, 2026).

**Open question: a saved holiday is sometimes missing from the list.** This test and the one for cancelling a deletion sometimes failed for holidays, because a holiday OrangeHRM had just saved wasn't in its list. It was then reproduced through the API alone, without the test suite: with four people signed in and changing holidays at the same time, 1 of 240 saved holidays was missing at first and appeared moments later. With one person signed in, none of 220 were. That difference is too small to prove that several people working at once is the cause, and other tests may have been using the same OrangeHRM at the time. Once, a holiday stayed missing from a wider date search until it was deleted. The cause isn't known. It could be OrangeHRM, or the local setup's database (MariaDB 11.8.10 on Windows), so it isn't reported as a defect. The holiday tests now run one after another as a precaution, and no holiday went missing in 30 repeat runs. They therefore don't cover several people changing holidays at once.

### Usernames must be unique

`test_duplicate_username_is_rejected` · TC-SITE-033 · REQ-4.3

- **Checks:** a username that's already taken is refused.
- **Why it matters:** two people with one username couldn't be told apart.
- **Pass means:** the form shows that it exists.
- **Fail means:** duplicate usernames are possible.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Weak passwords are refused

`test_weak_password_is_rejected` · TC-SITE-034 · REQ-4.3

- **Checks:** a password that's too short, or has no capital letter, number or special character, is refused with the reason.
- **Why it matters:** weak passwords are the easiest way into an HR system.
- **Pass means:** all four rules are enforced.
- **Fail means:** the rule named in the result isn't enforced.
- **Limits:** It checks the message on the form.
- **Latest result:** all 4 cases passed locally in Chromium (December 16, 2026).

### A disabled user can't sign in

`test_disabled_user_cannot_sign_in` · TC-SITE-035 · REQ-4.4

- **Checks:** after an administrator disables an account, signing in shows "Account disabled".
- **Why it matters:** someone who leaves must lose access at once.
- **Pass means:** the account is really blocked.
- **Fail means:** a disabled person still has access.
- **Limits:** It covers new sign-ins, not a session that was already open.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### A system user can be deleted

`test_user_can_be_deleted` · TC-SITE-036 · REQ-4.4

- **Checks:** a deleted user is no longer found.
- **Why it matters:** old accounts are a security risk.
- **Pass means:** the account is gone.
- **Fail means:** the account still exists.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### A pay grade needs a sensible salary range

`test_pay_grade_currency_range` · TC-SITE-042 · REQ-4.5

- **Checks:** a maximum below the minimum is refused, and a correct range is saved.
- **Why it matters:** a reversed range makes every salary check wrong.
- **Pass means:** the range is checked and stored.
- **Fail means:** impossible ranges are accepted, or correct ones aren't saved.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Locations can be searched

`test_locations_can_be_searched` · TC-SITE-043 · REQ-4.5

- **Checks:** searching for Toronto shows one location, and Reset shows all of them again.
- **Why it matters:** long lists are unusable without a working search.
- **Pass means:** search and reset both work.
- **Fail means:** the search or the reset is broken.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Organization units can be maintained

`test_organization_unit_can_be_added_edited_and_deleted` · TC-SITE-044 · REQ-4.6

- **Checks:** a unit is added to the organization chart, renamed and deleted.
- **Why it matters:** reports and access follow this structure.
- **Pass means:** all three changes were saved.
- **Fail means:** the chart can't be maintained.
- **Limits:** The unit has an ID and a description, because without them editing fails. See the next entry.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### A unit with only a name can be edited

`test_organization_unit_with_only_a_name_can_be_edited` · TC-SITE-045 · REQ-4.6

- **Checks:** a unit saved without an ID or description can be renamed.
- **Why it matters:** both fields are optional, so leaving them empty shouldn't lock the unit.
- **Pass means:** the defect is fixed. The test is then reported as a failure, as a reminder to remove its "expected to fail" mark.
- **Fail means:** the change is refused with "Invalid Parameter", which doesn't say what to fix. This is the current, known result.
- **Limits:** See [BUG-ORANGEHRM-005](../bug-reports/BUG-ORANGEHRM-005-organization-unit-without-description-cannot-be-edited.md).
- **Latest result:** expected failure locally in Chromium (December 16, 2026), because of BUG-ORANGEHRM-005.

### Organization details are kept

`test_organization_details_can_be_changed` · TC-SITE-046 · REQ-4.6

- **Checks:** a changed fax number is still there after reopening the page.
- **Why it matters:** these details appear on official documents.
- **Pass means:** the change was stored.
- **Fail means:** the change was lost.
- **Limits:** It changes one field, then restores it.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Email subscribers can be added and deleted

`test_subscriber_can_be_added_and_deleted` · TC-SITE-047 · REQ-4.6

- **Checks:** a person is added to a notification and removed.
- **Why it matters:** subscribers decide who hears about leave requests.
- **Pass means:** both changes were saved.
- **Fail means:** notifications can't be managed.
- **Limits:** No email is sent.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Settings forms enforce their required fields

`test_settings_required_fields` · TC-SITE-048 · REQ-4.6

- **Checks:** blank email settings and user forms can't be saved.
- **Why it matters:** incomplete settings fail later, when they're harder to trace.
- **Pass means:** each required field is marked.
- **Fail means:** the form named in the result accepts incomplete data.
- **Latest result:** all 2 cases passed locally in Chromium (December 16, 2026).

### A module can be switched off and on

`test_module_can_be_switched_off_and_on` · TC-SITE-049 · REQ-4.6

- **Checks:** Buzz leaves the menu when its module is switched off and returns when it's switched on.
- **Why it matters:** companies hide what they don't use.
- **Pass means:** the switch works both ways.
- **Fail means:** the setting has no effect, or a module can't be restored.
- **Limits:** It checks the menu, not whether the module's address is blocked.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Language settings can be saved

`test_language_settings_are_saved` · TC-SITE-050 · REQ-4.6

- **Checks:** the language and date format form saves successfully.
- **Why it matters:** it affects every user.
- **Pass means:** the form works.
- **Fail means:** the settings can't be saved.
- **Limits:** Nothing is changed, because the setting applies to everyone. Other languages aren't tested.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Optional profile fields can be shown or hidden

`test_optional_employee_fields_can_be_switched_on` · TC-SITE-051 · REQ-4.6

- **Checks:** the military service field appears on a profile only while its setting is on.
- **Why it matters:** not every country may collect this information.
- **Pass means:** the setting controls the profile.
- **Fail means:** the setting has no effect.
- **Limits:** It covers one of the four settings.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### An invalid brand color is refused

`test_branding_rejects_an_invalid_color` · TC-SITE-052 · REQ-4.6

- **Checks:** "zzz" isn't accepted as a color.
- **Why it matters:** a broken theme would affect every screen.
- **Pass means:** the form shows that it's invalid.
- **Fail means:** an unusable theme could be published.
- **Limits:** Publishing a theme isn't tested, because it changes every screen for everyone.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### LDAP settings enforce their required fields

`test_ldap_required_fields` · TC-SITE-053 · REQ-4.6

- **Checks:** switching LDAP on without its required details is refused.
- **Why it matters:** a half-configured company login could lock people out.
- **Pass means:** the missing details are marked.
- **Fail means:** incomplete LDAP settings could be saved.
- **Limits:** No LDAP server is available, so the connection itself isn't tested.
- **Latest result:** passed locally in Chromium (December 16, 2026).
