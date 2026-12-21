# The PHP reference

OrangeHRM-Python is a port of PHP OrangeHRM 5.9.1. The PHP reference is the original, running locally, so
that the same suite can run against both and show what the migration kept, broke or fixed. The Python app
never uses it. It is the "before" in a before-and-after comparison.

`scripts/php_reference.py` builds and looks after it. Everything about it is written down in that script
rather than in somebody's shell history, so it can be rebuilt the same way at any time.

## Commands

```bash
python scripts/php_reference.py create --snapshot artifacts/history/php/ref.sql   # build it and load the snapshot
python scripts/php_reference.py create --seed                                     # or a fresh install plus the test data
python scripts/php_reference.py status                                            # is it up, installed, in the right time zone?
python scripts/php_reference.py restore artifacts/history/php/ref.sql             # back to the saved state
python scripts/php_reference.py snapshot artifacts/history/php/ref.sql            # save the current state
python scripts/php_reference.py start | stop
python scripts/php_reference.py autostart                                         # start it with your login session
python scripts/php_reference.py destroy --yes                                     # remove the pod and its data
```

Options before the command: `--name` (default `ohrm-ref`; the containers are `<name>-app` and `<name>-db`),
`--port` (default 8181, bound to 127.0.0.1 only), `--container-tool` (podman, else docker).

## What `create` does

1. Creates two named volumes, `<name>-db` and `<name>-app`. Data in named volumes survives rebuilding a
   container and `podman volume prune`; data in anonymous volumes doesn't.
2. Starts MariaDB 10.11 and the official `orangehrm/orangehrm:5.9.1` image in one pod, both in this
   machine's time zone. PHP takes its zone from `php.ini`, not from `TZ`, so the app container writes one
   before Apache starts.
3. Installs OrangeHRM with its own non-interactive installer, `installer/cli_install.php`, and deletes the
   installer's configuration afterwards, because it holds the passwords.
4. Loads the snapshot (`--snapshot`) or adds the test data with `scripts/seed_local_data.py` (`--seed`).
5. Runs `status`.

It takes about three minutes.

## Why the time zone matters

A reference in UTC is ahead of a browser in California every evening. In those hours the browser asks for
this week's timesheet, the server's date is already tomorrow, and the timesheet tests fail on PHP only. A
reference built by `create` runs in this machine's zone, so the dates agree at any hour. `regression.py`
reads PHP's zone from the app container and runs the suite in it, so an older reference in UTC still works.

## Checking it

`status` reports the containers, the sign-in page, the time zone of PHP and of the database clock, and the
number of employees. It exits with 1 and says what to do when:

- a container isn't running, or the sign-in page doesn't answer with 200;
- the database is in an anonymous volume;
- PHP or the database runs in another time zone than this machine.

## Keeping it clean

Test runs clean up after themselves, but a run that is stopped halfway, or work done by hand on the
reference, leaves data behind, and that data can make tests fail on PHP only. Restore the snapshot before a
regression run (`regression.py run php --php-snapshot artifacts/history/php/ref.sql` does it for you), and
take a new snapshot only from a reference you know is clean.

## Rebuilding an existing reference

```bash
python scripts/php_reference.py snapshot artifacts/history/php/before-rebuild.sql   # keep what is there
python scripts/php_reference.py destroy --yes
python scripts/php_reference.py create --snapshot artifacts/history/php/ref.sql
```
