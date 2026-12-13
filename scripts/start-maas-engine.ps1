$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root

$defaultUrl = "https://api.modelarts-maas.com/v2/chat/completions"
$url = Read-Host "hp_9An5-v-l_XGBtOiho2X42Z6Y5Y0jkU25i7tLD8-gqCOZhqCt1f2-o9MYa8wEge54zMvfgxWG-ghn_viae4A"
if ([string]::IsNullOrWhiteSpace($url)) { $url = $defaultUrl }

$secureKey = Read-Host "hp_9An5-v-l_XGBtOiho2X42Z6Y5Y0jkU25i7tLD8-gqCOZhqCt1f2-o9MYa8wEge54zMvfgxWG-ghn_viae4A" -AsSecureString
$bstr = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($secureKey)
try {
    $plainKey = [Runtime.InteropServices.Marshal]::PtrToStringAuto($bstr)
} finally {
    [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($bstr)
}

$env:AI_JUDGE_MODE = "maas"
$env:MAAS_API_URL = $url
$env:MAAS_API_KEY = $plainKey
$env:MAAS_MODEL = "DeepSeek-V4.1-Flash-1017"

Write-Host ""
Write-Host "环境变量已设置（仅当前 PowerShell 窗口有效，Key 不会保存到文件）" -ForegroundColor Green
Write-Host ("MAAS_API_URL = " + $env:MAAS_API_URL)
Write-Host ("MAAS_MODEL   = " + $env:MAAS_MODEL)
Write-Host "正在启动规则引擎..."
python -m engine.api_server --port