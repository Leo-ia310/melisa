#!/usr/bin/env bash
set -euo pipefail
for app in frappe erpnext hrms; do
  (
    cd "/workspace/development/frappe-bench/apps/$app"
    test "$(git remote get-url upstream)" = "https://github.com/frappe/$app.git"
    original_head=$(git rev-parse HEAD)
    if [ "$(git rev-parse --is-shallow-repository)" = true ]; then
      git config remote.upstream.promisor true
      git config remote.upstream.partialclonefilter blob:none
      git fetch --unshallow --filter=blob:none --tags upstream
    fi
    test "$(git rev-parse HEAD)" = "$original_head"
    test "$(git rev-parse --is-shallow-repository)" = false
    printf '%s: %s commits; HEAD %s; historial original conservado\n' "$app" "$(git rev-list --count HEAD)" "$original_head"
  )
done
