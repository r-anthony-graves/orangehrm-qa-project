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
| Org structure | 12 job titles, 4 employment statuses, 4 job categories, 3 pay grades, 5 skills, 3 locations (US, GB, CA), 5 subunits (QA nested under Engineering), 2 termination reasons |
| Employees | 21 (`SEED0001`-`SEED0021`): varied titles, departments, statuses, locations, nationalities, a 3-level reporting hierarchy, names with accents/apostrophes/hyphens (`Zoë O'Brien-Smith`, `Carlos Núñez`), and 2 terminated (past) employees |
| System users | `seed.admin` (Admin role), `seed.ess1`-`seed.ess4` (ESS), `seed.disabled` (ESS, disabled) |
| Leave | Leave period Jan 1-Dec 31, 4 leave types, entitlements for every active employee for this and next year (Annual 20, Sick 10, Casual 5), 6 requests: 2 Taken, 1 Rejected, 1 Scheduled, 2 Pending Approval |

Leave request dates are relative to the day the script first runs, so a re-run on a later day will add a second set rather than match the first.

## Notes

- Employee ids use the `SEED` prefix so seeded rows are easy to find or filter out.
- To reset, restore a DB backup or delete the `SEED*` employees and `seed.*` users in the UI; the script has no teardown.
- Request bodies are never logged, so passwords do not reach the console.
