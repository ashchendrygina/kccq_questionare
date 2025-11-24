#! /usr/bin/env bash
set -e

python /app/app/backend_pre_start.py

celery -A app.worker beat -l info
