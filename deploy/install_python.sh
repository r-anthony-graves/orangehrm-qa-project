#!/usr/bin/env bash
# Installs the Python port as a systemd service on 127.0.0.1:8000. Run as root from /opt/orangehrm.
set -euo pipefail
cd "$(dirname "$0")"; set -a; . ./.env; set +a
id ohrm >/dev/null 2>&1 || useradd --system --create-home --home-dir /opt/orangehrm-python --shell /usr/sbin/nologin ohrm
if [ -d /opt/orangehrm-python/app/.git ]; then git -C /opt/orangehrm-python/app pull --ff-only
else sudo -u ohrm git clone https://github.com/r-anthony-graves/orangehrm-python.git /opt/orangehrm-python/app; fi
cd /opt/orangehrm-python/app
sudo -u ohrm python3 -m venv .venv && sudo -u ohrm .venv/bin/pip install -q -e .
mkdir -p /opt/orangehrm-python/data && chown ohrm: /opt/orangehrm-python/data
if [ ! -s /opt/orangehrm-python/data/orangehrm.sqlite3 ]; then
  sudo -u ohrm env ORANGEHRM_DB=/opt/orangehrm-python/data/orangehrm.sqlite3 ORANGEHRM_ADMIN_PASSWORD="$PY_ADMIN_PASSWORD" TZ=UTC \
    .venv/bin/python -m orangehrm install --encrypt
fi
install -m 644 "$OLDPWD/orangehrm-python.service" /etc/systemd/system/
systemctl daemon-reload && systemctl enable --now orangehrm-python
