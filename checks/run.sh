#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I sharp-exact.py
python3 -I bridge-exact.py
python3 -I distinct.py
python3 -I window.py
