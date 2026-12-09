@echo off
setlocal
cd /d "%~dp0\.."
start "CrossCheck Engine" cmd /k "python -m engine.api_server --port 8090"
start "CrossCheck API" cmd /k "cd apps\api && node dist\main.js"
start "CrossCheck Web" cmd /k "cd apps\web && set NEXT_PUBLIC_API_BASE_URL=http://127.0.0.1:3001/api && node node_modules\next\dist\bin\next start -p 3000"
echo Started: Web http://127.0.0.1:3000  API http://127.0.0.1:3001/api  Engine http://127.0.0.1:8090
endlocal