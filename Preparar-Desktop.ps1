$ErrorActionPreference='Stop'
Set-Location $PSScriptRoot
New-Item -ItemType Directory -Force .local | Out-Null
$secret=Join-Path $PSScriptRoot '.local\admin-password.txt'
if(-not(Test-Path -LiteralPath $secret)){
  New-Item -ItemType File -Path $secret | Out-Null
  & "$env:SystemRoot\System32\WindowsPowerShell\v1.0\powershell.exe" -NoProfile -ExecutionPolicy Bypass -File (Join-Path $PSScriptRoot 'runtime\maintenance\Protect-Backup.ps1') -TargetPath $secret
  if($LASTEXITCODE -ne 0){throw 'No se pudo proteger el archivo de acceso'}
  $random=New-Object byte[] 36
  $generator=[Security.Cryptography.RandomNumberGenerator]::Create()
  $generator.GetBytes($random)
  $generator.Dispose()
  [IO.File]::WriteAllText($secret,[Convert]::ToBase64String($random),(New-Object Text.UTF8Encoding $false))
}
& docker volume inspect melisa_bench-data --format '{{.Name}}' | Out-Null
if($LASTEXITCODE -ne 0){throw 'Primero instalar backend-base con Instalar-MELISA.bat. Ver COLABORACION.md.'}
# Un volumen nuevo pertenece a root: el usuario frappe necesita escribir en estas
# dos carpetas. Sin recursion, para no tocar los montajes de referencia.
& docker compose -f compose.sqlite.yml run --rm --no-deps --user root stage bash -c 'mkdir -p /workspace/development/frappe-bench && chown frappe:frappe /workspace/development /workspace/development/frappe-bench'
if($LASTEXITCODE -ne 0){throw 'No se pudieron preparar los permisos del volumen'}
& docker compose -f compose.sqlite.yml run --rm --no-deps stage
if($LASTEXITCODE -ne 0){throw 'No se pudo preparar el código y los recursos del escritorio'}
& docker compose -f compose.sqlite.yml up -d dev
if($LASTEXITCODE -ne 0){throw 'No se pudo iniciar el entorno de desarrollo'}
& docker compose -f compose.sqlite.yml exec -T dev python /opt/lab/prepare.py
if($LASTEXITCODE -ne 0){throw 'No se pudo preparar Bench'}
& docker compose -f compose.sqlite.yml exec -T dev bash /opt/lab/install.sh
if($LASTEXITCODE -ne 0){throw 'No se pudo instalar el sitio SQLite; conservar el error y los datos'}
& docker compose -f compose.sqlite.yml exec -T -w /workspace/development/frappe-bench dev env/bin/python /opt/lab/configure_desktop.py
if($LASTEXITCODE -ne 0){throw 'No se pudo aplicar el logo y el vocabulario en español'}
