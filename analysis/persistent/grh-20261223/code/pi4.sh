#!/bin/bash
# From here: bash code/pi4.sh
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 524288
g++ -std=c++17 -Wall -Wextra -O3 code/pi4.cpp -o .work/pi4
timeout 1200 python3 -I -B -S code/pi4.py .work/pi4
