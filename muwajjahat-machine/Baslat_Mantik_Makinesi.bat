@echo off
chcp 65001 >nul
title Muwajjahat / Muveccehat Makinesi v1.8
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
    echo [1/2] Python sanal ortami olusturuluyor (.venv)...
    python -m venv .venv
    ".venv\Scripts\pip.exe" install -e .
)
echo [2/2] Mantik Makinesi Web Arayuzu baslatiliyor: http://127.0.0.1:8000
start "" "http://127.0.0.1:8000"
".venv\Scripts\python.exe" -m muwajjahat_machine serve --host 127.0.0.1 --port 8000
pause
