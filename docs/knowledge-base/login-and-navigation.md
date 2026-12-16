# Login, Dashboard and Navigation

These tests cover getting into the application, moving around it and signing out. If they fail, most other browser tests will fail too, so check them first.

Source: [`test_login.py`](../../tests/test_login.py), [`test_dashboard.py`](../../tests/test_dashboard.py), [`test_navigation.py`](../../tests/test_navigation.py) · [All pages](README.md)

### Valid login

`test_valid_login` · TC-LOGIN-001 · REQ-1.1

- **Checks:** signing in with a valid administrator account opens the Dashboard.
- **Why it matters:** if valid users can't sign in, nothing else in the application is usable.
- **Pass means:** the login form accepted the account and the Dashboard heading appeared.
- **Fail means:** login is broken, the configured account is wrong, or the site is slow or down. If nearly every browser test fails too, suspect the site or the account.
- **Latest result:** passed on the public demo and locally, in Chromium, Firefox and WebKit (December 16, 2026).

### Invalid login

`test_invalid_login` · TC-LOGIN-002 · REQ-1.2

- **Checks:** signing in with a made-up username and password shows "Invalid credentials". It captures the form before, during and after the attempt.
- **Why it matters:** an unknown user must be kept out, and a real user who mistypes needs a clear message.
- **Pass means:** the error message appeared.
- **Fail means:** the message is missing or reworded. The serious possibility is that the login was accepted, so check the screenshot first.
- **Latest result:** passed on the public demo and locally, in Chromium, Firefox and WebKit (December 16, 2026).

![Login page showing the Invalid credentials message](images/invalid-login-error.png)

### Every wrong combination is rejected the same way

`test_invalid_login_credentials_rejected` · runs 3 times · related to REQ-1.2

- **Checks:** three combinations get the same "Invalid credentials" message: wrong username and password, real username with wrong password, and wrong username with a real password.
- **Why it matters:** if the message differed, an attacker could work out which usernames exist.
- **Pass means:** all three attempts were refused with the same message.
- **Fail means:** one combination was accepted or got a different message. The name of the failed case shows which one.
- **Limits:** the "real" values are the public demo's built-in account. On an installation with a different administrator, all three cases are simply unknown logins. The test also doesn't compare response times, which can reveal usernames too.
- **Latest result:** passed on the public demo and locally, in Chromium, Firefox and WebKit (December 16, 2026).

### Username and password are required

`test_required_username_and_password` · TC-LOGIN-003 · REQ-1.3

- **Checks:** submitting an empty login form shows a "Required" message.
- **Why it matters:** people should be told what's missing instead of getting a confusing login error.
- **Pass means:** at least one "Required" message appeared.
- **Fail means:** empty logins are no longer caught by the form, or the wording changed.
- **Limits:** both fields are empty and one message is enough to pass, so it doesn't prove that each field is checked separately.
- **Latest result:** passed on the public demo and locally, in Chromium, Firefox and WebKit (December 16, 2026).

### Dashboard loads after login

`test_dashboard_loads_after_login` · TC-DASH-001 · REQ-2.1

- **Checks:** a signed-in user who opens the Dashboard sees its heading.
- **Why it matters:** the Dashboard is the first page everyone sees.
- **Pass means:** the page opened and the session was accepted.
- **Fail means:** the page didn't load in time, or the session was lost.
- **Limits:** it checks the heading, not whether each dashboard widget shows correct data.
- **Latest result:** passed on the public demo and locally, in Chromium, Firefox and WebKit (December 16, 2026).

### PIM module opens

`test_pim_navigation` · TC-PIM-001 · REQ-3.1

- **Checks:** clicking **PIM** (the employee records module) in the side menu opens the PIM page.
- **Why it matters:** all employee record work starts here.
- **Pass means:** the menu link works and the right page opened.
- **Fail means:** the link, the page or the administrator's access to it is broken.
- **Latest result:** passed on the public demo and locally, in Chromium, Firefox and WebKit (December 16, 2026).

### Admin module opens

`test_admin_navigation` · TC-ADMIN-001 · REQ-4.1

- **Checks:** clicking **Admin** in the side menu opens the Admin page.
- **Why it matters:** user accounts and system settings are managed here.
- **Pass means:** the menu link works and the right page opened.
- **Fail means:** the link, the page or the administrator's access to it is broken.
- **Limits:** it uses an administrator. The [role tests](api-roles.md) check that other users are kept out.
- **Latest result:** passed on the public demo and locally, in Chromium, Firefox and WebKit (December 16, 2026).

### Logout

`test_logout` · TC-LOGOUT-001 · REQ-10.1

- **Checks:** choosing **Logout** from the user menu returns to the login page.
- **Why it matters:** people on shared computers need to be able to end their session.
- **Pass means:** the login page appeared after logging out.
- **Fail means:** the menu or logout is broken, and the user may still be signed in.
- **Limits:** it doesn't prove that protected pages are closed afterwards. A [separate test](requirement-evidence.md#protected-pages-stay-closed-after-logout) covers that.
- **Latest result:** passed on the public demo and locally, in Chromium, Firefox and WebKit (December 16, 2026).
