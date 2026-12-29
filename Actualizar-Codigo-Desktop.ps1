$ErrorActionPreference='Stop'
Set-Location $PSScriptRoot
# Guardar formularios antes de actualizar. Nunca usa el Compose del ERP original.
& docker compose -f compose.sqlite.yml --profile app stop --timeout 30 web worker scheduler
if($LASTEXITCODE -ne 0){throw 'No se pudieron suspender las escrituras'}
try {
  & docker compose -f compose.sqlite.yml exec -T dev python /opt/lab/full_backup.py
  if($LASTEXITCODE -ne 0){throw 'No se pudo crear el respaldo previo'}
  & docker compose -f compose.sqlite.yml run --rm --no-deps stage python /opt/lab/stage_desktop.py --refresh
  if($LASTEXITCODE -ne 0){throw 'No se pudo actualizar la copia de código'}
  & docker compose -f compose.sqlite.yml up -d dev
  if($LASTEXITCODE -ne 0){throw 'No se pudo iniciar Bench'}
  & docker compose -f compose.sqlite.yml exec -T -w /workspace/development/frappe-bench dev bench --site melissa-sqlite.localhost migrate
  if($LASTEXITCODE -ne 0){throw 'Falló la migración; conservar respaldo y registro'}
  & docker compose -f compose.sqlite.yml exec -T -w /workspace/development/frappe-bench dev env/bin/python /opt/lab/configure_desktop.py
  if($LASTEXITCODE -ne 0){throw 'No se pudo aplicar la marca y el idioma'}
} finally {
  & docker compose -f compose.sqlite.yml --profile app up -d --wait --wait-timeout 180
}
