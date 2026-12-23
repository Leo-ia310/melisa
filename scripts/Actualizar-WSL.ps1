$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path $PSScriptRoot -Parent
$installerPath = Join-Path $projectRoot '.local/wsl.3.0.5.0.x64.msi'
if (-not (Test-Path -LiteralPath $installerPath)) {
    New-Item -ItemType Directory -Force -Path (Join-Path $projectRoot '.local') | Out-Null
    Invoke-WebRequest -UseBasicParsing -Uri 'https://github.com/microsoft/WSL/releases/download/3.0.5/wsl.3.0.5.0.x64.msi' -OutFile $installerPath
}
$signature = Get-AuthenticodeSignature -LiteralPath $installerPath
if ($signature.Status -ne 'Valid' -or $signature.SignerCertificate.Subject -notmatch 'O=Microsoft Corporation') {
    throw 'El instalador no tiene una firma Microsoft valida. No se ejecutara.'
}
$msiLog = Join-Path $projectRoot '.local/wsl-install.log'
$installerArguments = '/i "{0}" /qn /norestart /L*v "{1}"' -f $installerPath,$msiLog
$process = Start-Process -FilePath msiexec.exe -ArgumentList $installerArguments -Verb RunAs -WindowStyle Hidden -Wait -PassThru
$process.ExitCode | Set-Content -LiteralPath (Join-Path $projectRoot '.local/wsl-install-exit.txt')
if ($process.ExitCode -eq 3010) { Write-Output 'WSL instalado. Windows solicita reiniciar; guardar el trabajo antes de hacerlo.' }
elseif ($process.ExitCode -eq 0) { Write-Output 'Actualizacion WSL completada.' }
else { throw "Windows Installer fallo: $($process.ExitCode). Revisar .local/wsl-install.log" }
