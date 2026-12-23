#!/usr/bin/env bash
set -euo pipefail
if ! grep -Fq '# MELISA_NODE_RUNTIME' /home/frappe/.bashrc; then
  cat >> /home/frappe/.bashrc <<'PROFILE'

# MELISA_NODE_RUNTIME
export PATH="/workspace/development/runtime/node-v26.15.1-linux-x64/bin:$PATH"
PROFILE
fi
exec sleep infinity
