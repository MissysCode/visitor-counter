#!/usr/bin/env bash
set -euxo pipefail

export MISSYCODES_ENV=production
exec gunicorn --workers 3 --bind 0.0.0.0:5000 wsgi:app
