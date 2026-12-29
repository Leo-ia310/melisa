$ErrorActionPreference='Stop'
Set-Location $PSScriptRoot
& docker compose -f compose.sqlite.yml up -d dev
if($LASTEXITCODE -ne 0){throw 'No se pudo iniciar el laboratorio'}
& docker compose -f compose.sqlite.yml --profile app stop --timeout 30 web worker scheduler
if($LASTEXITCODE -ne 0){throw 'No se pudieron pausar las escrituras'}
try {
  & docker compose -f compose.sqlite.yml exec -T dev python /opt/lab/full_backup.py
  if($LASTEXITCODE -ne 0){throw 'No se pudo crear el respaldo'}
  & docker compose -f compose.sqlite.yml exec -T dev python -c "from pathlib import Path; import sys; sys.exit(12 if not Path('/workspace/development/demo-dataset.json').exists() else 0)"
  if($LASTEXITCODE -eq 12){
    & docker compose -f compose.sqlite.yml exec -T -w /workspace/development/frappe-bench dev env/bin/python /opt/lab/seed_demo.py
    if($LASTEXITCODE -ne 0){throw 'No se pudo preparar el conjunto inicial de datos ficticios'}
  } elseif($LASTEXITCODE -ne 0){throw 'No se pudo comprobar el manifiesto inicial'}
  foreach($script in @('enrich_names.py','enrich_hr.py','enrich_business.py','enrich_operations.py','enrich_cleanup.py','verify_population.py','refresh_population_search.py')) {
    & docker compose -f compose.sqlite.yml exec -T -w /workspace/development/frappe-bench dev env/bin/python "/opt/lab/$script"
    if($LASTEXITCODE -ne 0){throw "La ampliación se detuvo en $script. El manifiesto permite reanudar sin duplicar."}
  }
  & docker compose -f compose.sqlite.yml exec -T dev python /opt/lab/full_backup.py
  if($LASTEXITCODE -ne 0){throw 'No se pudo guardar el respaldo final'}
} finally {
  & docker compose -f compose.sqlite.yml --profile app up -d --wait --wait-timeout 180
}
