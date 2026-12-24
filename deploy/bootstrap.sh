#!/usr/bin/env bash
# One-time server setup for a fresh Ubuntu 24.04 IONOS VPS. Run as root: bash bootstrap.sh
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get update && apt-get -y upgrade
apt-get -y install ufw fail2ban unattended-upgrades git python3 python3-venv python3-pip \
  ca-certificates curl debian-keyring debian-archive-keyring apt-transport-https gnupg
# Docker (official repo)
install -m 0755 -d /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
echo "deb [signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu $(. /etc/os-release && echo $VERSION_CODENAME) stable" > /etc/apt/sources.list.d/docker.list
# Caddy (official repo)
curl -1sLf https://dl.cloudsmith.io/public/caddy/stable/gpg.key | gpg --dearmor -o /usr/share/keyrings/caddy.gpg
curl -1sLf https://dl.cloudsmith.io/public/caddy/stable/debian.deb.txt > /etc/apt/sources.list.d/caddy.list
apt-get update && apt-get -y install docker-ce docker-compose-plugin caddy
# Firewall: SSH + web only; the apps listen on 127.0.0.1 anyway
ufw default deny incoming && ufw allow OpenSSH && ufw allow 80/tcp && ufw allow 443/tcp && ufw --force enable
# SSH keys only
sed -i 's/^#\?PasswordAuthentication.*/PasswordAuthentication no/;s/^#\?PermitRootLogin.*/PermitRootLogin prohibit-password/' /etc/ssh/sshd_config
systemctl reload ssh
# 1 GB swap as headroom on small plans
[ -f /swapfile ] || { fallocate -l 1G /swapfile; chmod 600 /swapfile; mkswap /swapfile; swapon /swapfile; echo '/swapfile none swap sw 0 0' >> /etc/fstab; }
mkdir -p /opt/orangehrm /var/www/portfolio
echo "Done. Next: copy deploy/* to /opt/orangehrm, create .env, run install_php.sh, install_python.sh, publish_portfolio.sh."
