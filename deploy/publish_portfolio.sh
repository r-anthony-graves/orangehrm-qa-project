#!/usr/bin/env bash
# Publishes the static Testing Process Page (docs/index.html plus what it links to). Run as root.
set -euo pipefail
cd "$(dirname "$0")"; set -a; . ./.env; set +a
[ -d /opt/orangehrm/src ] && git -C /opt/orangehrm/src pull --ff-only || git clone --depth 1 https://github.com/r-anthony-graves/orangehrm-qa-project.git /opt/orangehrm/src
rsync -a --delete /opt/orangehrm/src/docs/ /var/www/portfolio/ 2>/dev/null || { apt-get -y install rsync; rsync -a --delete /opt/orangehrm/src/docs/ /var/www/portfolio/; }
install -m 644 Caddyfile /etc/caddy/Caddyfile
systemctl restart caddy
echo "https://$DOMAIN  https://php.$DOMAIN  https://py.$DOMAIN"
