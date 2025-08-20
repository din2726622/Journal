@echo off
chcp 65001 >nul
title Oljieavskiljare Journal Server

echo.
echo ========================================
echo    🛢️  Oljieavskiljare Journal Server
echo ========================================
echo.

echo Kontrollerar Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python hittades inte!
    echo Ladda ner Python från: https://python.org
    echo.
    pause
    exit /b 1
)

echo ✅ Python hittades
echo.
echo Startar server...
echo.

python server.py

echo.
echo Server stoppad. Tryck på en tangent för att avsluta...
pause >nul