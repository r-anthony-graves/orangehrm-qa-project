# Local test data (seed)

`scripts/seed_local_data.py` loads test data into the **local** OrangeHRM stack (`stack\start.ps1`, app on `:8080`, MariaDB on `:3306`) through the app's REST API v2. It never touches the public demo: it exits unless `BASE_URL` in `.env` is `localhost` / `127.0.0.1` / `::1`.

```powershell
python scripts/seed_local_data.py --dry-run   # log in, show counts, write nothing
python scripts/seed_local_data.py             # seed; safe to re-run
```

Idempotent: every record is looked up first and only created when missing, so a re-run (or a re-run after a partial failure) creates no duplicates. The API is used instead of SQL so ids, password hashes and cross-table links stay valid.

Auth comes from `.env` (`ORANGEHRM_USERNAME` / `ORANGEHRM_PASSWORD`, an Admin account). Seeded login accounts use `SEED_USER_PASSWORD` from `.env`; if unset, the local-only default in the script is used.

## What gets created

| Area | Data |
|---|---|
| Org structure | 12 job titles, 4 employment statuses, 4 job categories, 3 pay grades, 5 skills, 4 locations (New York, London, Toronto, Long Beach), 5 subunits (QA nested under Engineering), 2 termination reasons |
| Employees | 21 (`SEED0001`-`SEED0021`): varied titles, departments, statuses, locations, nationalities, a 3-level reporting hierarchy, names with accents/apostrophes/hyphens (`Zoë O'Brien-Smith`, `Carlos Núñez`), and 2 terminated (past) employees |
| Admin employee | The installer-created employee `0001` (Ray Graves, the `.env` login) gets a job record (QA Engineer, Quality Assurance, Technicians, Full-Time Contract, Long Beach Office, joined 7 days before first run) and Marcus Whitfield (`SEED0002`) as direct supervisor. Blanks only: fields that already have a value are never overwritten. |
| System users | `seed.admin` (Admin role), `seed.ess1`-`seed.ess4` (ESS), `seed.disabled` (ESS, disabled), plus one ESS account per derived role (below) |
| Leave | Leave period Jan 1-Dec 31, 4 leave types, entitlements for every active employee for this and next year (Annual 20, Sick 10, Casual 5), 6 requests: 2 Taken, 1 Rejected, 1 Scheduled, 2 Pending Approval |

Leave request dates are relative to the day the script first runs, so a re-run on a later day will add a second set rather than match the first.

## Data for every role

OrangeHRM has 7 roles, but only Admin and ESS can be set on a user. The other five are computed from the employee's relationships, so the script creates the relationship plus an ESS login for the employee who holds it.

| Role | Login | Why that employee holds it |
|---|---|---|
| Admin | `seed.admin` | Set directly on the user |
| ESS | `seed.ess1`-`seed.ess4` | Set directly on the user |
| Supervisor | `seed.supervisor` (Grace Mwangi) | Has direct reports (Sales team) |
| ProjectAdmin | `seed.projectadmin` (Daniel Okafor) | Admin of 2 projects (2 customers) |
| HiringManager | `seed.hiringmanager` (Marcus Whitfield) | Hiring manager of the QA vacancy (2 vacancies, 4 candidates: applied, shortlisted, interview scheduled, rejected) |
| Interviewer | `seed.interviewer` (Noah Becker) | On the interview panel (with Elena Kowalski) |
| Reviewer | `seed.reviewer` (Hannah Lindqvist) | Reviewer of an active review for Tariq Hussain (2 KPIs on the Finance Analyst title) |

Also defined once, only if the app was blocking on it: the **timesheet period** (Monday start). Every Time API returns 403 until it exists.

Verified by logging in as each user: the role-specific API responds for that user (e.g. the interviewer sees only the scheduled candidate) and returns 403 for a plain ESS user.

## OAuth client for Postman

The script also ensures one **public** OAuth 2.0 client named `OrangeHRM QA - Postman collections` (Authorization Code + PKCE, redirect `https://oauth.pstmn.io/v1/callback`, no secret) and logs its `clientId`. That value is the `{{clientId}}` variable in `postman/environments/OrangeHRM Local.postman_environment.json`. The client is created with `confidential: false` explicitly, because the API treats an omitted value as confidential, which makes the token endpoint demand a secret. See `docs/test-execution/postman-collections.md`.

## Notes

- Employee ids use the `SEED` prefix so seeded rows are easy to find or filter out.
- To reset, restore a DB backup or delete the `SEED*` employees and `seed.*` users in the UI; the script has no teardown.
- Request bodies are never logged, so passwords do not reach the console.
