#!/usr/bin/env bash
set -euo pipefail
cd /workspace/development/frappe-bench
case "${1:-}" in
  web) exec bench serve --port 8000 --noreload ;;
  socketio) exec node apps/frappe/socketio.js ;;
  worker) exec bench worker --queue short,default,long ;;
  scheduler) exec bench schedule ;;
  watch) exec bench watch ;;
  *) echo 'Servicio desconocido' >&2; exit 2 ;;
esac
