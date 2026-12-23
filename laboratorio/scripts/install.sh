#!/usr/bin/env bash
set -euo pipefail
umask 077
cd /workspace/development/frappe-bench
if [ ! -f sites/melissa-sqlite.localhost/site_config.json ]; then
  python /opt/lab/create_site.py
fi
bench --site melissa-sqlite.localhost install-app erpnext
bench --site melissa-sqlite.localhost install-app hrms
bench --site melissa-sqlite.localhost set-config host_name http://melissa-sqlite.localhost:8001
env/bin/python /opt/lab/setup_company.py
bench --site melissa-sqlite.localhost enable-scheduler
bench --site melissa-sqlite.localhost list-apps
