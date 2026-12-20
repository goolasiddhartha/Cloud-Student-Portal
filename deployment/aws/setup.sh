#!/usr/bin/env bash
set -euo pipefail

if [[ "${EUID}" -ne 0 ]]; then
  echo "Run this script with sudo, for example: sudo bash deployment/aws/setup.sh" >&2
  exit 1
fi

APP_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
APP_USER="studentportal"
SERVICE_NAME="student-portal"
NGINX_SITE="/etc/nginx/sites-available/${SERVICE_NAME}"
SYSTEMD_UNIT="/etc/systemd/system/${SERVICE_NAME}.service"
ENV_FILE="/etc/${SERVICE_NAME}/${SERVICE_NAME}.env"

if [[ ! -f "${APP_DIR}/requirements.txt" || ! -f "${APP_DIR}/backend/app.py" ]]; then
  echo "Could not find the project files next to deployment/aws/setup.sh." >&2
  exit 1
fi

export DEBIAN_FRONTEND=noninteractive
apt-get update
apt-get install -y \
  ca-certificates \
  certbot \
  curl \
  git \
  nginx \
  openssl \
  python3-venv \
  python3-certbot-nginx

if ! id "${APP_USER}" >/dev/null 2>&1; then
  useradd --system --user-group --home-dir "${APP_DIR}" \
    --no-create-home --shell /usr/sbin/nologin "${APP_USER}"
fi

chown -R "${APP_USER}:${APP_USER}" "${APP_DIR}"
install -d -o "${APP_USER}" -g "${APP_USER}" -m 0750 "${APP_DIR}/backend/data"

if [[ ! -x "${APP_DIR}/.venv/bin/python" ]]; then
  runuser -u "${APP_USER}" -- python3 -m venv "${APP_DIR}/.venv"
fi
runuser -u "${APP_USER}" -- \
  "${APP_DIR}/.venv/bin/python" -m pip install -r "${APP_DIR}/requirements.txt"

install -d -m 0755 /etc/student-portal
if [[ ! -f "${ENV_FILE}" ]]; then
  umask 077
  printf 'SECRET_KEY=%s\n' "$(openssl rand -hex 32)" > "${ENV_FILE}"
fi
chown root:root "${ENV_FILE}"
chmod 0600 "${ENV_FILE}"

sed "s|__APP_DIR__|${APP_DIR}|g" \
  "${APP_DIR}/deployment/aws/student-portal.service" > "${SYSTEMD_UNIT}"
chmod 0644 "${SYSTEMD_UNIT}"

install -m 0644 "${APP_DIR}/deployment/aws/nginx.conf" "${NGINX_SITE}"
ln -sfn "${NGINX_SITE}" "/etc/nginx/sites-enabled/${SERVICE_NAME}"
if [[ -L /etc/nginx/sites-enabled/default ]]; then
  rm /etc/nginx/sites-enabled/default
fi

nginx -t
systemctl daemon-reload
systemctl enable --now "${SERVICE_NAME}"
systemctl enable nginx
systemctl restart nginx
curl --fail --silent --show-error --retry 5 --retry-connrefused \
  --retry-delay 1 --max-time 10 http://127.0.0.1/health
echo

echo
echo "Deployment setup is complete."
echo "Check status: sudo systemctl status ${SERVICE_NAME} nginx"
echo "Local health check: curl http://127.0.0.1/health"
echo "Open the instance public IPv4 address over HTTP after allowing port 80 in its security group."
echo "For HTTPS, configure a DNS name to this instance and follow the README certbot instructions."
