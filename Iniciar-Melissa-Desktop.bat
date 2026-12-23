@echo off
setlocal
set "ELECTRON_RUN_AS_NODE="
set "APP=%~dp0desktop\dist\MELISA Desktop-win32-x64\MELISA Desktop.exe"
if not exist "%APP%" (
  echo No se encontro el ejecutable. Consulte desktop\README.md.
  pause
  exit /b 1
)
start "" "%APP%"
