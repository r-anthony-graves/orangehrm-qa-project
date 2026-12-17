# Site-Wide Checks, Sign-In and Dashboard

Every screen is opened once, and ordinary employees and specialist roles are kept out of screens that aren't theirs. The sign-in and dashboard tests here fill gaps left by the [earlier ones](login-and-navigation.md).

These tests run only against a local OrangeHRM with the [seed data](../database/seed-data.md). They create temporary employees and records, and delete them afterwards.

Source: [`test_every_screen.py`](../../tests/site/test_every_screen.py), [`test_sign_in_and_dashboard.py`](../../tests/site/test_sign_in_and_dashboard.py), [`test_specialist_access.py`](../../tests/site/test_specialist_access.py) · [All pages](README.md)

### Every screen opens

`test_screen_opens` · TC-SITE-105 · REQ-17.1

- **Checks:** each of 124 screens shows the right heading and main content, and none of its requests fail.
- **Why it matters:** it finds a broken screen anywhere in the application, including ones rarely visited.
- **Pass means:** the screen loaded with its data.
- **Fail means:** the result names the screen, and the message shows which part or request failed.
- **Limits:** Opening a screen doesn't prove its functions work. The other tests do that. Two requests that always fail in OrangeHRM 5.9.1 are allowed: a 403 for tax details and a 404 for job specifications.
- **Latest result:** all 124 cases passed locally in Chromium (December 16, 2026).

### The password is hidden while typing

`test_password_is_masked` · TC-SITE-001 · REQ-1.2

- **Checks:** the password box hides what is typed.
- **Why it matters:** anyone nearby could otherwise read it.
- **Pass means:** the box is a password field, so the browser masks it.
- **Fail means:** the password would be visible on screen.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### One blank sign-in field is pointed out

`test_one_blank_sign_in_field` · TC-SITE-002 · REQ-1.3

- **Checks:** with only the username or only the password filled in, the empty field alone shows "Required".
- **Why it matters:** the user should know exactly which field to fix.
- **Pass means:** the message appears once, under the right field.
- **Fail means:** the form was sent incomplete, or the wrong field was marked.
- **Limits:** It covers TC-LOGIN-004.
- **Latest result:** all 2 cases passed locally in Chromium (December 16, 2026).

### The password reset page opens

`test_forgotten_password_page_opens` · TC-SITE-003 · REQ-1.4

- **Checks:** "Forgot your password?" leads to the reset page.
- **Why it matters:** it's the only way back in for someone who forgot their password.
- **Pass means:** the link works and the page isn't blank.
- **Fail means:** users couldn't start a password reset.
- **Limits:** No reset email is sent, because the local setup has no mail server.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### The dashboard shows its widgets

`test_dashboard_widgets_are_shown` · TC-SITE-006 · REQ-2.1

- **Checks:** all seven dashboard widgets are visible for an administrator.
- **Why it matters:** a widget that fails to load is easy to miss.
- **Pass means:** every widget appears.
- **Fail means:** the missing widget is named in the failure.
- **Limits:** It doesn't check the numbers inside the charts.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Quick Launch shortcuts open the right screen

`test_quick_launch_shortcuts` · TC-SITE-007 · REQ-2.3

- **Checks:** each of the six shortcuts leads to the screen it names.
- **Why it matters:** a shortcut to the wrong place wastes time and looks broken.
- **Pass means:** all six lead to the right address.
- **Fail means:** the shortcut named in the result is wrong or dead.
- **Latest result:** all 6 cases passed locally in Chromium (December 16, 2026).

### Searching the menu filters the modules

`test_menu_search_filters_the_modules` · TC-SITE-008 · REQ-2.3

- **Checks:** typing "Lea" leaves only Leave in the side menu.
- **Why it matters:** it's the quickest way to a module.
- **Pass means:** only the match is shown.
- **Fail means:** the filter shows too much or too little.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### About shows the installed version

`test_about_shows_the_version` · TC-SITE-009 · REQ-2.3

- **Checks:** the About window says OrangeHRM OS 5.9.1.
- **Why it matters:** a defect report is only useful with the right version.
- **Pass means:** the tests ran against the version these results are for.
- **Fail means:** the version changed, so the results may need reviewing.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### The Leave menu shows its options

`test_leave_options_are_shown` · TC-SITE-054 · REQ-5.1

- **Checks:** all seven Leave menu options are visible to an administrator.
- **Why it matters:** a missing option makes its screens hard to find.
- **Pass means:** every option is there.
- **Fail means:** the missing option is named in the failure.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### The Back button shows nothing after logout

`test_back_button_after_logout_shows_no_data` · TC-SITE-073 · REQ-10.2

- **Checks:** after signing out from My Info, pressing Back shows the sign-in page and no personal details.
- **Why it matters:** on a shared computer, the next person could otherwise read them.
- **Pass means:** the earlier page wasn't shown again.
- **Fail means:** personal data stays readable after logout.
- **Limits:** It runs in Chromium. Other browsers keep pages in memory differently.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Employees don't see administrator menus

`test_employee_sees_only_their_own_menus` · TC-SITE-106 · REQ-17.2

- **Checks:** Admin, PIM, Recruitment and Maintenance aren't in an ordinary employee's menu.
- **Why it matters:** people should only be offered what they can use.
- **Pass means:** the menu matches the role.
- **Fail means:** an administrator module is shown to an employee.
- **Limits:** Hiding a menu isn't protection by itself. The next test covers that.
- **Latest result:** passed locally in Chromium (December 16, 2026).

### Employees can't open administrator screens by address

`test_employee_cannot_open_admin_screens` · TC-SITE-107 · REQ-17.2

- **Checks:** opening eight administrator screens directly gives HTTP 403 (forbidden).
- **Why it matters:** a hidden menu doesn't stop someone who knows the address.
- **Pass means:** the server itself refuses.
- **Fail means:** an employee can reach the screen named in the result.
- **Limits:** It covers eight screens, not all of them.
- **Latest result:** all 8 cases passed locally in Chromium (December 16, 2026).

### Specialists reach only their own screens

`test_specialist_reaches_only_their_own_screens` · TC-SITE-121 · REQ-17.2

- **Checks:** a project admin, a hiring manager, an interviewer and a reviewer each open their own screen. Seven other screens are refused by address, and the **Admin** menu isn't shown.
- **Why it matters:** OrangeHRM gives these roles automatically, from a project, vacancy, interview or review, so nobody grants the access by hand.
- **Pass means:** each role opens what it needs and nothing else that was tried.
- **Fail means:** the message names the screen that should have been refused.
- **Limits:** It covers seven screens for each role, not all of them. A reviewer is always also the employee's supervisor, so they can open the employee list.
- **Latest result:** all 4 cases passed locally in Chromium (December 16, 2026).
