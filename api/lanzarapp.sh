#!/bin/bash
set -a
source .env
set +a
gunicorn --workers 3 --bind 127.0.0.1:8000 lanzar:app