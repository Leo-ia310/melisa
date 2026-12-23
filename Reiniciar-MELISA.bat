@echo off
cd /d "%~dp0"
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0scripts\MELISA.ps1" Reiniciar
set "MELISA_CODE=%ERRORLEVEL%"
if not "%MELISA_CODE%"=="0" pause
exit /b %MELISA_CODE%
