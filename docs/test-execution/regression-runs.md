# Regression runs

`scripts/regression.py` runs the suite from a known starting point and compares the result with the
last good run, so a run answers "what got worse?" rather than only "what failed?".

```powershell
python scripts/regression.py run port --app-dir ..\OrangeHRM-Python   # fresh install, seed, run, stop
python scripts/regression.py snapshot-php ref.sql                     # once: save the PHP database
python scripts/regression.py run php --php-snapshot ref.sql           # restore it, seed, run
python scripts/regression.py run url --url http://127.0.0.1:8080      # any running instance, as it is
python scripts/regression.py run port -m smoke                        # a marker subset
python scripts/regression.py run port --accept                        # and make this run the baseline
python scripts/regression.py run port -- -k leave                     # after --: straight to pytest
python scripts/regression.py compare artifacts\history\php\baseline.json artifacts\history\port\baseline.json
```

## Targets

| Target | Starting point | Needs |
|---|---|---|
| `port` | a new OrangeHRM-Python database in a temporary folder, served on `--port` (8010) for the run and stopped after; `--encrypt` turns field encryption on | the OrangeHRM-Python checkout and its `.venv` (`--app-dir`, or `ORANGEHRM_PYTHON_DIR`) |
| `php` | the reference database restored from `--php-snapshot` (skip the option to use it as it is); the suite and browser run in the server's timezone, read from PHP in the app container (or given with `--php-tz`), so dates agree at any hour | the reference containers (`--php-app-container` and `--php-db-container`, default `ohrm-ref-app` and `ohrm-ref-db`; podman or docker), built with [`scripts/php_reference.py`](php-reference.md) |
| `url` | whatever the instance holds | `--url` |

Every target is then seeded with `scripts/seed_local_data.py` (`--no-seed` to skip) and run with
`-n 4 --dist loadgroup` (`-n 1` for one test at a time). Credentials come from `--admin-user` /
`--admin-password`, or `ORANGEHRM_USERNAME` / `ORANGEHRM_PASSWORD`.

## What a run leaves

Under `artifacts/history/<target>/` (gitignored):

- `<stamp>.json`: every test's outcome, reruns, duration and failure line, plus the target, both
  commits, the markers and the run time. The small plugin `scripts/regression_plugin.py` writes it,
  because JUnit XML keeps only the final result and so hides reruns.
- `<stamp>.md`: the summary that is also printed.
- `<stamp>/`: pytest's HTML report, JUnit XML, log, Playwright traces of failures and, for `port`,
  the server log.

## Reading the summary

The run is compared with the target's baseline for the same selection of tests (markers plus anything
after `--`), made with `--accept`: `baseline.json` for the whole suite, `baseline-smoke.json` for
`-m smoke`, `baseline-tests-site-test-records-py.json` for `-- tests/site/test_records.py` and so on.
Without one, it is compared with the target's previous run of the same selection, and otherwise with
nothing. A run of one file is never compared with the whole suite, where every other test would show
as missing. Retry options (`--reruns`, `--reruns-delay`, `--only-rerun`, `--rerun-except`) change how
failures are retried, not which tests run, so they are not part of the selection: a full run with
`-- --reruns 0` is compared with `baseline.json`, and its flaky tests show up as new failures.

| Section | Meaning |
|---|---|
| New failures | passed (or failed as expected) in the baseline, fail now. These are the regressions. |
| Fixed | failed in the baseline, pass now. Consider `--accept`. |
| Flaky | passed only after a rerun. `--reruns 2` hides these in the normal report. |
| Still failing | failed in both, such as a known defect. |
| Now skipped / Missing | stopped running: often a seeding or setup problem that can hide a regression. |
| New tests | not in the baseline. |

Exit status: `0` no new failures, `1` new failures (without a baseline: any failure), `2` the run
could not be set up (port in use, install, restore or seed failed).

## Comparing the PHP reference with OrangeHRM-Python

Run the same markers against both targets, then `compare` the two runs: a test that passes on one
and fails on the other points at a difference between the applications, not at the test. The
strict `xfail` for an upstream defect shows here as a difference by design.

## Keeping the PHP snapshot clean

A run is only as good as its starting point. Take the snapshot from a reference holding only the
installed data plus whatever the seed adds, and retake it after using the reference for anything
else: settings left behind (an LDAP configuration, for example) or stray records (two employees with
the same ID) show up as failures on PHP only.

## Suggested routine

- Before a push: `run port -m smoke` (about a minute).
- After a feature: `run port -m "<role group>"` for the area it touched.
- Nightly, from cron or a systemd timer: `run port` and `run php --php-snapshot ...`, then
  `compare` (about 20 minutes each on this suite).
- After a deliberate change in results: look at the summary, then `--accept` to move the baseline.
