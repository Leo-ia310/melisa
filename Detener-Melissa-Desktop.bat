@echo off
setlocal
set "ELECTRON_RUN_AS_NODE="
set "APP=%~dp0desktop\dist\MELISA Desktop-win32-x64\MELISA Desktop.exe"
if not exist "%APP%" exit /b 1
start "" "%APP%" --quit-and-stop
