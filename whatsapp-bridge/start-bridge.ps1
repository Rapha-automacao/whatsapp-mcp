[Console]::OutputEncoding = [Text.Encoding]::UTF8
$env:WEBHOOK_ENABLED = "false"
$env:WHATSAPP_DEVICE_NAME = "Claude Desktop"
Set-Location $PSScriptRoot
if (-not (Test-Path (Join-Path $PSScriptRoot 'store'))) { New-Item -ItemType Directory (Join-Path $PSScriptRoot 'store') | Out-Null }
& .\whatsapp-bridge.exe 2>&1 | Tee-Object -FilePath (Join-Path $PSScriptRoot 'store\bridge.log')
