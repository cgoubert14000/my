@echo off
title Panel IPTV
cd /d "%~dp0"
where py >nul 2>nul && (set PY=py -3) || (set PY=python)
if not exist .venv (
  echo Creation de l environnement Python...
  %PY% -m venv .venv || (echo Python introuvable : installe-le depuis https://www.python.org/downloads/ en cochant "Add python.exe to PATH" & pause & exit /b 1)
)
echo Installation des dependances...
.venv\Scripts\python -m pip install -q --disable-pip-version-check -r requirements.txt
echo.
echo  Panel IPTV demarre :  http://localhost:8080/admin   (admin / admin)
echo  Ferme cette fenetre pour arreter le panel.
echo.
start "" http://localhost:8080/admin
.venv\Scripts\python -m uvicorn app.main:app --host 0.0.0.0 --port 8080 --proxy-headers --forwarded-allow-ips *
pause
