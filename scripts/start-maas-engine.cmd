@echo off
setlocal
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0start-maas-engine.ps1"
endlocal