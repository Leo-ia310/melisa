param([ValidateSet('Iniciar','Detener','Estado','Probar')][string]$Accion = 'Estado')
$ErrorActionPreference = 'Stop'
Set-Location (Split-Path $PSScriptRoot -Parent)
function Invoke-Lab {
    & docker compose -f compose.sqlite.yml --profile app @args
    if ($LASTEXITCODE -ne 0) { throw "Docker Compose terminó con código $LASTEXITCODE" }
}
switch ($Accion) {
    'Iniciar' { Invoke-Lab up -d --wait --wait-timeout 180 }
    'Detener' { Invoke-Lab stop --timeout 60 }
    'Estado' { Invoke-Lab ps -a }
    'Probar' {
        # Solo el sitio ficticio del laboratorio. No ejecutar contra empresas reales.
        foreach ($script in 'test_transactions.py','verify_site.py','verify_worker.py','evidence.py','backup_check.py') {
            Invoke-Lab exec -T -w /workspace/development/frappe-bench dev env/bin/python "/opt/lab/$script"
        }
    }
}
