@echo off
setlocal
cd /d "%~dp0\.."
start "" powershell -NoExit -Command "Set-Location '%CD%'; Write-Host 'CrossCheck PowerShell 已就绪' -ForegroundColor Green; Write-Host ('当前目录: ' + (Get-Location).Path); Write-Host '下一步：按步骤 2 设置 AI_JUDGE_MODE / MAAS_API_URL / MAAS_API_KEY / MAAS_MODEL'"
endlocal