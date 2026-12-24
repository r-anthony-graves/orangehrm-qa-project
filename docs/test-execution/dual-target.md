# Testing two apps: OrangeHRM (PHP) and OrangeHRM-Python

One suite, kept in this repository, tests both the original OrangeHRM 5.9.1 and
[OrangeHRM-Python](https://github.com/r-anthony-graves/orangehrm-python), the port that replaces it.
The port repository holds no copy of it.

## Three layers

| Layer | Question | Runs against | Status |
|---|---|---|---|
| Conformance | Does each app meet the requirements? | PHP and the port, one at a time, same collection | API Suite passes 97 of 97 on the port; PHP run pending |
| Parity (A/B) | Do the two apps answer the same request the same way? | Both at once, responses diffed | 228 comparisons, no differences (`-m parity`) |
| Port regression | Did the port get worse since the last good run? | The port, against an accepted baseline | `scripts/regression.py run port` |

## Run the API Suite on either app

Start the app, seed it, then run the collection with the environment's `baseUrl` set to that app.

```powershell
# The port (fresh database, serve on 8010)
python scripts/regression.py run port --app-dir ..\OrangeHRM-Python      # pytest, or:
python scripts/seed_local_data.py                                         # BASE_URL=http://127.0.0.1:8010/web
postman collection run "postman/collections/OrangeHRM - API Suite.postman_collection.json" `
  -e "postman/environments/OrangeHRM Local.postman_environment.json" `
  --env-var "baseUrl=http://127.0.0.1:8010/web" --env-var "seedPassword=$env:SEED_USER_PASSWORD" --no-report-events

# The original: same command with the PHP URL, for example http://localhost:8080/web/index.php
```

Local apps only: the collection writes and deletes data. The two apps differ on purpose in a few places
(address form without `index.php`, token format, storage); see "Differences from upstream" in the port's README.
The collection's checks accept both address forms.

## A/B parity

```powershell
# Fresh port, seeded, compared with the PHP app answering on 8080 (the whole suite runs too; add -m parity for A/B only)
python scripts/regression.py run port --php-url http://localhost:8080 -m parity
# Or point at two running, seeded apps
$env:PARITY_PHP_URL = "http://localhost:8080"; $env:PARITY_PY_URL = "http://127.0.0.1:8010"
python -m pytest -m parity -n 4 --dist loadgroup
```

Read requests and refused requests only, so neither app changes. The test runner page lists the group as "A/B parity". Differences that are accepted go in the [register](../parity/known-differences.md).

## Where things are

`postman/collections/` (API Suite, User Stories, REST API v2 docs, Demo Smoke), `postman/environments/`,
`jira/` (Xray imports, tracker, defects), `docs/traceability/` (requirement to test). Parity collections and the
known-differences register will be added here as the layers are built.
