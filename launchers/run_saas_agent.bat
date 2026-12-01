@echo off
title HawkVzon AI SaaS Edge Agent
cd /d "%~dp0.."
echo ===================================================================
echo     ???? HAWKVZON AI ??? ENTERPRISE SAAS EDGE SURVEILLANCE AGENT
echo ===================================================================
echo  [Edge Core] 100%% Local Face Recognition & Threat Profiling
echo  [Privacy]   DPDP Act 2023 Compliant (Fernet AES-128 Biometric Vault)
echo  [Latency]   Fast-Path Ingress (<0.01ms) & 0 Cloud Video Tokens
echo  [Cloud]     Multi-Tenant Event Dispatch to app.hawkvzon.com
echo ===================================================================

set PYTHON_EXE=C:\Users\Abhijeet\AppData\Local\Programs\Python\Python310\python.exe
if not exist "%PYTHON_EXE%" (
    set PYTHON_EXE=python
)

echo ===================================================================
echo Starting HawkVzon SaaS Web Server on http://localhost:5000 ...
echo [NOTE] Browser will open automatically!
echo [TIP]  Do NOT press Ctrl+C in this window (Ctrl+C shuts down the server).
echo ===================================================================
start "" http://localhost:5000
"%PYTHON_EXE%" app\web_server.py

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo [ERROR] Agent stopped unexpectedly with exit code %ERRORLEVEL%.
    pause
)


