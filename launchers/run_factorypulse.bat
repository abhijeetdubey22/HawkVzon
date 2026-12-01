@echo off
title HawkVzon FactoryPulse - NavUtkarsh 2026
cd /d "%~dp0.."
echo ===================================================================
echo     ???? HAWKVZON AI: FACTORYPULSE (PS-04 INDUSTRY & SAFETY)
echo         NavUtkarsh x Leo Club Hackathon 2026 (Boisar)
echo ===================================================================
echo  [Location] Plant Unit #04, Tarapur MIDC, Boisar
echo  [Edge Core] Zero-Touch 30 FPS Face + Optical Perimeter Safety
echo  [Latency]   14.2ms On-Premise Decision Ingress
echo ===================================================================

set PYTHON_EXE=C:\Users\Abhijeet\AppData\Local\Programs\Python\Python310\python.exe
if not exist "%PYTHON_EXE%" (
    set PYTHON_EXE=python
)

echo Starting FactoryPulse Command Portal on http://localhost:3000 ...
"%PYTHON_EXE%" app\factorypulse_server.py 3000

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo [ERROR] Server terminated with exit code %ERRORLEVEL%.
    pause
)


