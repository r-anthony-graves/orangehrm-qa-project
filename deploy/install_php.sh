#!/usr/bin/env bash
# Runs OrangeHRM's own CLI installer inside the app container. Run once, from /opt/orangehrm.
set -euo pipefail
cd "$(dirname "$0")"; set -a; . ./.env; set +a
docker compose up -d
until docker compose exec -T db healthcheck.sh --connect --innodb_initialized; do sleep 3; done
if docker compose exec -T app test -s /var/www/html/lib/confs/Conf.php; then echo "already installed"; exit 0; fi
cfg=$(mktemp); trap 'rm -f "$cfg"; docker compose exec -T app rm -f /var/www/html/installer/cli_install_config.yaml' EXIT
python3 - "$cfg" <<PY
import json, os, sys
e = os.environ
json.dump({
 "database": {"hostName": "db", "hostPort": "3306", "databaseName": "orangehrm",
   "privilegedDatabaseUser": "root", "privilegedDatabasePassword": e["DB_ROOT_PASSWORD"],
   "useSameDbUserForOrangeHRM": "y", "orangehrmDatabaseUser": "root",
   "orangehrmDatabasePassword": e["DB_ROOT_PASSWORD"], "isExistingDatabase": "n", "enableDataEncryption": "y"},
 "admin": {"adminEmployeeFirstName": "Demo", "adminEmployeeLastName": "Admin", "adminUserName": "Admin",
   "adminPassword": e["PHP_ADMIN_PASSWORD"], "workEmail": "admin@example.com", "contactNumber": "",
   "registrationConsent": False},
 "organization": {"name": "OrangeHRM Demo (PHP)", "country": "US"},
 "license": {"agree": "y"}}, open(sys.argv[1], "w"))
PY
docker compose cp "$cfg" app:/var/www/html/installer/cli_install_config.yaml
docker compose exec -T -w /var/www/html app php installer/cli_install.php
docker compose exec -T app chown -R www-data:www-data /var/www/html/lib/confs /var/www/html/src
echo "PHP OrangeHRM installed on 127.0.0.1:8181"
