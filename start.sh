#!/usr/bin/env bash
# Lancement sans Docker : ./start.sh  (port 8080 par défaut, PORT=xxxx pour changer)
set -e
cd "$(dirname "$0")"
[ -d .venv ] || python3 -m venv .venv
.venv/bin/pip install -q -r requirements.txt
exec .venv/bin/python run.py
