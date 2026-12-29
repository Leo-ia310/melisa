$ErrorActionPreference='Stop'
Set-Location $PSScriptRoot
& docker compose -f compose.sqlite.yml up -d dev
if($LASTEXITCODE -ne 0){throw 'No se pudo iniciar el laboratorio'}
& docker compose -f compose.sqlite.yml exec -T dev python -c "from pathlib import Path; import sys; sys.exit(12 if Path('/workspace/development/enriched-dataset.json').exists() else 0)"
if($LASTEXITCODE -eq 12){
  & (Join-Path $PSScriptRoot 'Ampliar-Datos.ps1')
  exit $LASTEXITCODE
}
if($LASTEXITCODE -ne 0){throw 'No se pudo comprobar el estado de los datos'}
# Conjunto fijo y ficticio: no importa ni toca la instalación original.
& docker compose -f compose.sqlite.yml --profile app stop --timeout 30 web worker scheduler
if($LASTEXITCODE -ne 0){throw 'No se pudieron suspender las escrituras'}
try {
  & docker compose -f compose.sqlite.yml exec -T dev python /opt/lab/full_backup.py
  if($LASTEXITCODE -ne 0){throw 'No se pudo crear el respaldo previo'}
  & docker compose -f compose.sqlite.yml exec -T -w /workspace/development/frappe-bench dev env/bin/python /opt/lab/seed_demo.py
  if($LASTEXITCODE -ne 0){throw 'La carga se detuvo. Conservar trazas; se puede reanudar sin duplicar'}
  & docker compose -f compose.sqlite.yml exec -T -w /workspace/development/frappe-bench dev env/bin/python /opt/lab/verify_demo.py
  if($LASTEXITCODE -ne 0){throw 'Falló la conciliación del conjunto de demostración'}
} finally {
  & docker compose -f compose.sqlite.yml --profile app up -d --wait --wait-timeout 180
}
