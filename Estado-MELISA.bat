@echo off
cd /d "%~dp0"
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0scripts\MELISA.ps1" Estado
set "MELISA_CODE=%ERRORLEVEL%"
pause
exit /b %MELISA_CODE%
