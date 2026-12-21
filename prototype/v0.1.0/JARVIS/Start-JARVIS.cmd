@echo off
setlocal
cd /d "%~dp0"
if not exist "%~dp0.venv\Scripts\python.exe" (
    echo Run Install-JARVIS.ps1 first.
    exit /b 1
)
"%~dp0.venv\Scripts\python.exe" -u "%~dp0launch.py" %*
exit /b %ERRORLEVEL%
