#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I controls.py
python3 -I check.py
