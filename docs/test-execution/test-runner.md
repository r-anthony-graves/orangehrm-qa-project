# Test Runner Page

A web page on your own computer for choosing tests, running them and watching the results. Every test is listed under its plain-English name from the [knowledge base](../knowledge-base/README.md).

![The test runner page during a run, with tests marked Passed, Running and Waiting](images/test-runner.png)

## Start it

Start OrangeHRM first ([setup](local-setup.md)). Then, from the repository root:

```powershell
python -m runner
```

The page opens at `http://127.0.0.1:8765/`. To quit, press Ctrl+C in the terminal. Any tests still running finish and remove their data first.

| Option | What it does |
|---|---|
| `--workers 2` | Runs that many tests at once. The default is 4 locally and 3 on the public demo. |
| `--port 9000` | Uses another port. |
| `--url http://127.0.0.1:8010` | Tests that OrangeHRM instead of the one in `.env`, for example OrangeHRM-Python. |
| `--php-url http://localhost:8080` | Turns on the A/B parity tests: the app at `--url` (the port) is compared with this PHP OrangeHRM. Choose the "A/B parity (PHP vs Python)" group. |
| `--no-browser` | Doesn't open the page for you. |

It needs nothing beyond the project's usual setup.

## Use it

- **Choose tests.** Filter by role, search, or tick individual tests. With nothing ticked, **Run** runs everything listed.
- **Open a test** to see what it checks, why it matters, its variations, and the reason if it failed.
- **Stop** starts no more tests, and lets the running ones finish and remove their data. **End now** ends them at once, which can leave test data in OrangeHRM.
- **Copy command** gives the pytest command for the same tests.
- **Open the full report** shows pytest's HTML report, with logs and screenshots.

**How this was tested**, at the top, opens the public [testing process page](testing-process-page.md).

The results shown at the start come from the last run recorded in `artifacts/reports/junit.xml`. If you run pytest yourself while the page is open, restart the runner to see those results.

## What the results mean

| Result | Meaning |
|---|---|
| Passed | Every variation passed. "1 retry" means a first attempt failed, so check the reason in the full report. |
| Failed | At least one variation failed (after its retries, if `--reruns` was given). |
| Known defect | The test found a reported OrangeHRM defect, as expected. See [bug reports](../bug-reports/). |
| Skipped | The test can't run against this OrangeHRM, for example because it changes data and the target is the public demo. |
| Not run | There is no result yet, or the run stopped first. |

## How it works

The page talks to a small server in `runner/`, which starts the same pytest command you would type. A pytest plugin writes a line for each start, retry and result, and the page reads them twice a second.

| File | Purpose |
|---|---|
| `catalog.py`, `labels.py` | List the tests, with names from the knowledge base and readable variations |
| `plugin.py` | Reports progress from pytest, and handles Stop |
| `run.py` | Starts, follows and stops one run at a time |
| `server.py`, `page.html` | The local server and the page |

**Security:** the server can start programs, so it accepts only your computer. It listens on `127.0.0.1`, refuses requests sent through another site's address, and needs a secret that changes at each start. The page sends test names, which must match known tests, and never a command. Don't put it behind a proxy or open its port to a network.

## Limits

- It runs Chromium only. For other browsers, use the [command line](run-options.md#browser).
- It allows one run at a time, but can't see a run you started elsewhere. Two runs against the same OrangeHRM can disturb each other.
- pytest's own logs aren't live on the page. They're in `artifacts/reports/test-runner/output.txt`.

## Test the runner

It has its own tests, which need neither OrangeHRM nor a browser. They aren't part of the OrangeHRM suite, so they don't change its totals:

```powershell
python -m pytest runner -o addopts=
```
