# Public demo on one IONOS VPS

One small Linux VPS serves three things over HTTPS (Caddy, automatic certificates):

| Address | What | How it runs |
|---|---|---|
| `https://DOMAIN` | Testing Process Page (`docs/`) | static files |
| `https://php.DOMAIN` | OrangeHRM 5.9.1, the PHP original | Docker: official image + MariaDB 10.11, on 127.0.0.1:8181 |
| `https://py.DOMAIN` | OrangeHRM-Python port | systemd + waitress + SQLite, on 127.0.0.1:8000 |

## Plan to buy

IONOS VPS Linux **M+** (2 vCores, 4 GB RAM, 120 GB NVMe, about $14/month, 30-day money-back; prices on
ionos.com/servers/vps as read 2026-12-24). Ubuntu 24.04. S+ (2 GB) is too tight for MariaDB, Apache/PHP and
Python together. A domain (any registrar, or IONOS) is needed for HTTPS on three names.
Shared web hosting is not used: it can run the PHP app but not the port or Docker, so one VPS is simpler.

## Steps

1. Order the VPS (Ray), choose Ubuntu 24.04, add an SSH public key at order time. Create DNS A records for
   `DOMAIN`, `php.DOMAIN`, `py.DOMAIN` pointing at the VPS IPv4.
2. `ssh root@IP`, then `git clone` this repo to `/opt/orangehrm/src` and `bash deploy/bootstrap.sh`
   (updates, firewall 22/80/443, SSH keys only, fail2ban, Docker, Caddy, swap).
3. Copy `deploy/*` to `/opt/orangehrm/`, copy `env.example` to `.env`, set `DOMAIN` and long random
   passwords (`chmod 600 .env`).
4. `./install_php.sh` (starts the containers and runs OrangeHRM's own CLI installer, data encryption on).
5. `./install_python.sh` (clones OrangeHRM-Python, installs, creates the database, starts the service).
6. `./publish_portfolio.sh` (copies `docs/` to the web root, installs the Caddyfile, restarts Caddy).
7. Check: three addresses answer, sign-in works on both apps, `tools/smoke.py` in the port repo against
   `https://py.DOMAIN`, and read-only API tests from this suite against the live URLs.

## Demo-data rules

- Public means demo data only. Non-default admin passwords (in `.env`, not in git). No real employee data.
- Optional: seed with `scripts/seed_local_data.py` / `tools/seed.py` (local stack only by their own rules, so
  run them on the VPS against 127.0.0.1) and give visitors a limited ESS user, not `Admin`.
- Do not run the write-heavy regression suite against the public site.
- Backups: `docker compose exec db mariadb-dump -uroot -p... orangehrm > php.sql` and copy the SQLite file; IONOS
  cloud backup is an optional paid add-on.

## Open items to verify on first deploy

- The port behind a proxy: check redirects and cookies use https (set a forwarded-header setting if not).
- PHP app container runs as the image's default user; `install_php.sh` mirrors `scripts/php_reference.py`.
- Updates: `docker compose pull && up -d` (PHP, pin the tag deliberately), `git pull` + restart (port).
