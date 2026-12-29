#!/bin/bash
# Here: bash code/count44.sh
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 524288
g++ -Wall -Wextra -std=c++17 -O3 code/pi4.cpp -o .work/count44
timeout 4800 python3 -I -B -S code/count44.py
