@echo off
cd /d "%~dp0"
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0scripts\MELISA.ps1" Iniciar
set "MELISA_CODE=%ERRORLEVEL%"
if "%MELISA_CODE%"=="0" goto abrir
pause
exit /b %MELISA_CODE%
:abrir
start "" "http://melisa.localhost:8000"
exit /b 0
