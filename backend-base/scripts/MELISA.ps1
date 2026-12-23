param([ValidateSet('Instalar','Iniciar','Detener','Reiniciar','Estado','Consola')][string]$Accion = 'Estado')
$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path $PSScriptRoot -Parent
Set-Location -LiteralPath $projectRoot
function Invoke-Compose {
    & docker compose @args
    if ($LASTEXITCODE -ne 0) { throw "Docker Compose fallo ($LASTEXITCODE)." }
}
function Test-DockerAvailable {
    $previousPreference = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    try {
        & docker info --format '{{.ServerVersion}}' *> $null
        return ($LASTEXITCODE -eq 0)
    } finally { $ErrorActionPreference = $previousPreference }
}
function Assert-Docker {
    if (Test-DockerAvailable) { return }
    if ($Accion -in @('Instalar','Iniciar','Reiniciar')) {
        $dockerDesktopPath = Join-Path $env:ProgramFiles 'Docker\Docker\Docker Desktop.exe'
        if (Test-Path -LiteralPath $dockerDesktopPath) {
            Write-Output 'Iniciando Docker Desktop...'
            Start-Process -FilePath $dockerDesktopPath -WindowStyle Hidden
            $deadline = (Get-Date).AddMinutes(3)
            do {
                Start-Sleep -Seconds 3
                if (Test-DockerAvailable) { return }
            } while ((Get-Date) -lt $deadline)
        }
    }
    throw 'Docker Desktop no esta disponible. Revisar su ventana y el estado de WSL.'
}
function Initialize-Secrets {
    $secretDir = Join-Path $projectRoot '.local'
    New-Item -ItemType Directory -Force -Path $secretDir | Out-Null
    $sid = [Security.Principal.WindowsIdentity]::GetCurrent().User.Value
    & icacls $secretDir /inheritance:r /grant:r "*${sid}:(OI)(CI)F" '*S-1-5-18:(OI)(CI)F' | Out-Null
    if ($LASTEXITCODE -ne 0) { throw 'No se pudieron proteger las credenciales con ACL.' }
    foreach ($file in @('db-password.txt','admin-password.txt')) {
        $target = Join-Path $secretDir $file
        if (-not (Test-Path -LiteralPath $target)) {
            $bytes = New-Object byte[] 36
            $rng = [Security.Cryptography.RandomNumberGenerator]::Create()
            try { $rng.GetBytes($bytes) } finally { $rng.Dispose() }
            [IO.File]::WriteAllText($target, [Convert]::ToBase64String($bytes), [Text.UTF8Encoding]::new($false))
        }
    }
}
Assert-Docker
switch ($Accion) {
    'Instalar' {
        Initialize-Secrets
        Invoke-Compose up -d mariadb redis-cache redis-queue dev
        Invoke-Compose exec -T --user root dev chown frappe:frappe /workspace/development
        Invoke-Compose exec -T dev bash /opt/melisa/bootstrap.sh
        Invoke-Compose --profile app up -d --wait --wait-timeout 240
        [IO.File]::WriteAllText((Join-Path $projectRoot '.local/installed.txt'), (Get-Date).ToString('o'))
    }
    'Iniciar' {
        if (-not (Test-Path '.local/installed.txt')) { throw 'Completar Instalar-MELISA.bat primero.' }
        Invoke-Compose --profile app up -d --wait --wait-timeout 240
    }
    'Detener' { Invoke-Compose --profile app --profile watch stop --timeout 60 }
    'Reiniciar' { Invoke-Compose --profile app --profile watch restart }
    'Estado' {
        Invoke-Compose --profile app --profile watch ps -a
        try {
            $response = Invoke-WebRequest 'http://127.0.0.1:8000/api/method/ping' -Headers @{Host='melisa.localhost'} -UseBasicParsing
            Write-Output $response.Content
        } catch { Write-Output ('HTTP no disponible: ' + $_.Exception.Message) }
    }
    'Consola' { Invoke-Compose exec dev bash }
}
