#!/bin/bash
# From here: bash code/mainterm.sh
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 524288
g++ -std=c++17 -O3 -Wall -Wextra code/mainterm.cpp -lgmpxx -lgmp -o .work/mainterm
.work/mainterm 127 10 38 >.work/maintoy.csv
python3 -I -B -S code/mainterm.py .work/maintoy.csv
timeout 2400 .work/mainterm 262144 10 120 >.work/mainterm.csv
cmp .work/mainterm.csv code/receipts/mainterm.csv
python3 -I -B -S code/mainterm.py
