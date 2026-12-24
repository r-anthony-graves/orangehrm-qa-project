# Design: a public Run button on the runner dashboard

**Status:** proposal, not built. Nothing is deployed or bought. Needs Ray's approval (see "Decisions for Ray").

## Goal

A visitor to `https://raygraves.com/qa/runner/` presses **Run**, picks one of Ray's own demo OrangeHRM instances
(the PHP original or the Python port, on IONOS), and watches a safe subset of the suite run and report results.

## Scope: a small subset only, never the full suite

Ray's rule: the public button is **not** the full test run. It runs a small, safe subset: smoke and read-only checks,
about 20 to 40 tests, **5 minutes at most** (hard timeout, then killed). The full suite (write tests, seeded roles,
`site`, `e2e`, regression runs) stays local only: the service has no way to select it, because suites are fixed
marker expressions in its own config and the visitor sends only an id. The local `python -m runner` remains the way
to run everything.

## Why it needs a server

`raygraves.com` is IONOS shared web hosting: static files and SFTP only, no Python, no long-running process, no
browser. The dashboard there is a static snapshot. A real run needs pytest, Playwright/Chromium and network access
to the targets, so something else must run them. The browser page on raygraves.com only *asks* that service.

## Architecture

```
Visitor browser ──HTTPS──> raygraves.com/qa/runner/   (static page, no secrets)
        │ fetch (CORS: only https://raygraves.com)
        ▼
https://run.DOMAIN  (Caddy, TLS)  ──> run-service (127.0.0.1:8770, systemd, non-root user)
                                          │ one job at a time
                                          ▼
                                   pytest subprocess (cwd = repo checkout, own temp dir, timeout)
                                          │ BASE_URL from allowlist only
                                          ▼
                           https://php.DOMAIN   https://py.DOMAIN   (demo OrangeHRM, same VPS)
```

Recommended host: the **same IONOS VPS M+** already planned in `deploy/` on branch `claude/project-thread-1et5gq`
(2 vCores, 4 GB, about $14/month), as one more systemd unit plus one Caddy site (`run.DOMAIN`). No new purchase beyond
that VPS. A separate small VPS for the runner is cleaner but doubles the cost; not recommended at the start.

### Run service

A new, small, standard-library-only module (`run_service/`), built on the existing `runner/` pieces
(`catalog.py`, `run.py`, `plugin.py` already start one pytest run safely from known test names). It differs from the
local runner in what it accepts, not in how it runs tests.

API (JSON, no cookies):

| Endpoint | Purpose |
|---|---|
| `GET /targets` | The allowlist: ids and labels, e.g. `php`, `python`. |
| `GET /suites` | The allowed suites: id, plain-English name, rough duration. |
| `POST /runs` `{target, suite}` | Queue a run. Returns `{id, position}` or `429` / `503` with a reason. |
| `GET /runs/{id}` | State (`queued`, `running`, `done`, `failed`, `timeout`), per-test results, summary. |
| `GET /status` | Is it busy, queue length, whether the service is paused. Used for the button state. |

## Safety rules

**Targets.** The request carries a target *id*, never a URL. The service maps id to a URL from its own config file
(`TARGETS=php:https://php.DOMAIN,python:https://py.DOMAIN`). Free text is never put into a command, an environment
variable or a path. Targets must resolve to the VPS's own addresses; the service refuses to start if one doesn't.

**Suites are a fixed allowlist of pytest marker expressions**, chosen by Ray, not by the visitor:

| Suite id | What | Command shape |
|---|---|---|
| `smoke` | Sign-in and dashboard checks in one browser | `-m smoke -n 1` |
| `api-read` | Read-only API tests | `-m "api and not write"` (see below) |
| `parity` | The A/B reads that compare PHP and the port | its own marker, reads only |

Never offered publicly: any test that writes data, any role test that needs seeded accounts, the regression run,
`scripts/seed_local_data.py`. The suite already refuses writes unless `BASE_URL` is localhost (`local_only`
fixture). That is a second lock, not the first: the service also enforces the allowlist itself, and the targets are
public URLs, so writes skip even if a marker were wrong. Before launch, collect-only each suite and check that no
selected test uses `local_only`, `seed_loaded` or `sign_in` for a seeded role (a CI-free check in
`run_service/test_suites.py`, run by hand like the rest).

**Credentials.** Demo accounts only. The service reads the demo password from a root-owned file
(`/etc/orangehrm-run/env`, mode 600) and passes it to pytest in the child's environment. It is never returned by
any endpoint, never in a log line, and the static page contains none. Admin credentials of the demo apps are not the
default `Admin/admin123`. Output returned to the browser is filtered: results and failure messages only, with the
password string redacted from anything echoed.

**Limits.**

- One run at a time, global. A queue of at most 3; a fourth gets `503 busy`.
- Per-IP: 1 active or queued run, and 6 runs per hour, 20 per day. A global cap of 100 runs per day.
- Each run has a hard timeout (5 minutes absolute maximum for any public suite; smoke about 3, api-read about 2), then the process group is killed
  (`SIGTERM`, then `SIGKILL` after 10 s). Output capped at 1 MB. Memory cap via systemd (`MemoryMax=1500M`),
  `CPUQuota=150%`, `TasksMax`.
- Browser suites use 1 worker. On 4 GB shared with MariaDB, PHP and the port, more than that risks the apps.
- The child runs as an unprivileged user with no write access to the repo checkout; temp dir per run, deleted after.

**CORS and request checks.** `Access-Control-Allow-Origin: https://raygraves.com` exactly (no `*`), only `GET`/`POST`/
`OPTIONS`, no credentials. Reject requests whose `Origin` header is present and different. Note that CORS only
protects browsers; scripts can call the API directly, so the rate limits above are what actually protect the
service. Optional extra: a Cloudflare Turnstile (free) check on `POST /runs`, verified server-side; recommended if
abuse appears.

**Resettable demo data.** The suites above only read, so the databases do not drift from runs. Visitors can still
change things through the demo apps' own login, so keep a nightly reset (cron): restore the MariaDB dump and SQLite
file taken right after the first good install (`php_reference.py snapshot/restore` already does this for PHP; the
port needs a copy of its SQLite file). A "Reset demo" button is *not* public: it is a command Ray runs by SSH.

**Logs and abuse controls.** Structured log per run: time, hashed client IP (salted; raw IP kept only in Caddy's
access log for 7 days), target, suite, result, duration. Failed/timeout runs and rate-limit hits are counted. fail2ban
watches the Caddy log for repeated 429s. Optional: block countries or ASN in Caddy if needed.

**Kill switch.** Three layers, fastest first:

1. `touch /etc/orangehrm-run/DISABLED`: the service checks it on every request and returns `503 paused`; the page
   shows "Runs are paused" and keeps showing the last snapshot. No restart needed.
2. `systemctl stop orangehrm-run`: stops the service and kills any child run.
3. Remove the `run.DOMAIN` site from Caddy, or the DNS record.

A watchdog also self-disables the service if 5 runs in a row fail for infrastructure reasons (target down), so a
broken demo does not burn the queue.

## Dashboard changes (raygraves.com)

- Keep the static snapshot as the default view and the fallback when the service is down or paused.
- Add a target dropdown and a suite dropdown, both filled from `GET /targets` and `GET /suites`, a **Run** button,
  and a live view that polls `GET /runs/{id}` every second. The button is disabled with a reason when busy,
  rate-limited or paused.
- The service URL is one constant in the page. The page holds no tokens or passwords; the visitor sees only what the
  API returns.
- The page is still uploaded by SFTP as today; only the new JavaScript and the API URL change.

## Cost

| Item | Cost | Notes |
|---|---|---|
| IONOS VPS Linux M+ | about $14/month | Already the plan in `deploy/`; hosts both demo apps and the run-service. 30-day money-back. |
| Domain / subdomains | one domain, already owned (raygraves.com) | Add `php.`, `py.`, `run.` A records. No extra cost if DNS is at IONOS. |
| TLS | free | Caddy automatic certificates. |
| Turnstile | free | Optional. |
| Total | about $14/month | The VPS is the whole cost. Doing nothing else is $0. |

Prices as listed in the existing deploy README (read 2026-12-24); confirm at order time.

## Setup steps

1. **Ray:** approve this design and the VPS purchase (nothing is bought before that). Order the VPS, Ubuntu 24.04, add an SSH key.
2. **Ray:** DNS A records for `php.`, `py.`, `run.` (on raygraves.com's DNS) pointing at the VPS.
3. Run the existing deploy kit (`bootstrap.sh`, `install_php.sh`, `install_python.sh`) so both demo apps are live. Seed demo data, snapshot it.
4. Build `run_service/` (about 400 lines, reusing `runner/`), `deploy/orangehrm-run.service`, the Caddy site, `env` file with the demo password. Add its tests (`python -m pytest run_service -o addopts=`).
5. Dry-run each suite from the VPS against both targets; confirm the collect-only check (no writes, no seeded roles).
6. Add the controls to the dashboard page and publish it to IONOS by SFTP. Test from a phone and from a different network.
7. Turn on the nightly reset and log rotation; write a short runbook (kill switch, reset, rotate password).

Rough effort: build and test about one working session, deploy about one more once the VPS exists.

## Risks and what remains

- **Resource contention.** Chromium on a 4 GB box shared with MariaDB and PHP could slow the demos. Mitigation: 1 worker, `MemoryMax`, API suites as the default. If it hurts, move the run-service to its own small VPS.
- **Public demo credentials.** Anyone can sign in to the demos if the password is shown; choose between a private demo password (visitors only see run results) and a published read-only demo user. The design assumes private.
- **Targets that are down** produce failed runs. The pre-flight check (`runner.run.check_target`) refuses to queue when the target doesn't answer, and says so.
- **Abuse.** Rate limits, caps, kill switch and optional Turnstile cover it, but a public endpoint that starts processes is always worth watching for the first weeks.
- Writes through the public page are intentionally impossible; destructive and seeded-role tests stay local.

## Decisions for Ray

1. Approve the VPS (about $14/month) shared with the demo apps, or a separate runner VPS (about $28/month total)?
2. Which suites should be public? Recommended: `smoke`, `api-read`, `parity`.
3. Private demo password (recommended) or a published read-only demo login?
4. Add Turnstile from day one, or only if abuse shows up?
5. Is `run.raygraves.com` OK as the service name, and are `php.` / `py.` OK for the targets?
