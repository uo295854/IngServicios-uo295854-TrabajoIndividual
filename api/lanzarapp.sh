#!/bin/bash
source venv/bin/activate
set -a
source .env
set +a
gunicorn gunicorn --workers 1 --threads 4 --bind 127.0.0.1:8000 --access-logfile - --no-control-socket lanzar:app