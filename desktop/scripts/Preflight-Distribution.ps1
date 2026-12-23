param([string]$DestinationRoot=(Join-Path $PSScriptRoot '..\..\distribucion'))
$ErrorActionPreference='Stop'
$resolved=[IO.Path]::GetFullPath($DestinationRoot)
$driveRoot=[IO.Path]::GetPathRoot($resolved)
$drive=New-Object IO.DriveInfo($driveRoot)
$minimum=20GB
$report=[ordered]@{at=(Get-Date).ToString('o');destination=$resolved;
  availableBytes=$drive.AvailableFreeSpace;requiredWorkspaceBytes=$minimum;
  passed=($drive.AvailableFreeSpace -ge $minimum);
  reason='Construcción, archivo offline y restauración independiente del backend; no borrar datos para obtener espacio.'}
$evidence=Join-Path $PSScriptRoot '..\evidencias\distribution-preflight.json'
$report | ConvertTo-Json | Set-Content -LiteralPath $evidence -Encoding utf8
if(-not $report.passed){
  Write-Output ('Preparación de distribución bloqueada: {0:N2} GiB disponibles; se requieren 20 GiB de espacio de trabajo.' -f ($drive.AvailableFreeSpace/1GB))
  exit 2
}
Write-Output 'Espacio suficiente para comenzar la construcción y restauración de prueba del paquete completo.'
