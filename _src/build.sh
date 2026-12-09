#!/bin/sh
# Construit tout : scripts, sites clients, empreintes de cache.
set -e
cd "$(dirname "$0")"
node build.mjs
python3 gen.py >/dev/null
python3 liens.py >/dev/null
python3 stamp.py
