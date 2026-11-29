@echo off
title WhatsApp MCP Bridge
tasklist /FI "IMAGENAME eq whatsapp-bridge.exe" 2>nul | find /I "whatsapp-bridge.exe" >nul
if not errorlevel 1 (
  echo A ponte ja esta em execucao. Saindo.
  exit /b 0
)
cd /d "%~dp0"
if not exist "%~dp0store" mkdir "%~dp0store"
set WEBHOOK_ENABLED=false
set WHATSAPP_DEVICE_NAME=Claude Desktop
"%~dp0whatsapp-bridge.exe" > "%~dp0store\bridge.log" 2>&1
