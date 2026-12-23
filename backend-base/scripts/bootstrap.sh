#!/usr/bin/env bash
set -euo pipefail
umask 077
if [ ! -w /workspace/development ]; then
  sudo chown frappe:frappe /workspace/development
fi
cd /workspace/development
export PYENV_VERSION=3.14
export NODE_OPTIONS='--max-old-space-size=2048 --v8-pool-size=1'
export RAYON_NUM_THREADS=2
bash /opt/melisa/install_node.sh
export PATH="/workspace/development/runtime/node-v26.15.1-linux-x64/bin:$PATH"
if [ ! -f frappe-bench/sites/apps.txt ]; then
  if [ -d frappe-bench ]; then
    echo 'Bench incompleto: revisar antes de reintentar, no se elimina automaticamente.' >&2
    exit 1
  fi
  bench init --python "$(pyenv which python)" --frappe-branch v16.67.1 --skip-redis-config-generation --skip-assets frappe-bench
fi
cd frappe-bench
bench set-config -g db_host mariadb
bench set-config -g redis_cache redis://redis-cache:6379
bench set-config -g redis_queue redis://redis-queue:6379
bench set-config -g redis_socketio redis://redis-queue:6379
bench set-config -g socketio_port 9000
bench set-config -gp developer_mode 1
bench set-config -g chromium_path /usr/lib/chromium/chromium-headless-shell
if [ ! -d apps/erpnext ]; then
  bench get-app --skip-assets --branch v16.64.0 https://github.com/frappe/erpnext.git
fi
if [ ! -d apps/hrms ]; then
  bench get-app --skip-assets --branch v16.61.0 https://github.com/frappe/hrms.git
fi
if [ ! -f sites/melisa.localhost/site_config.json ]; then
  python /opt/melisa/create_site.py
fi
bench --site melisa.localhost install-app erpnext
bench --site melisa.localhost install-app hrms
bench use melisa.localhost
bench --site melisa.localhost set-config host_name http://melisa.localhost:8000
bench --site melisa.localhost enable-scheduler
bench build
bench --site melisa.localhost migrate
env/bin/python /opt/melisa/setup_company.py
bench --site melisa.localhost list-apps
