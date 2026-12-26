#!/bin/bash
# Here: bash code/compare.sh
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 1048576
g++ -DGRID_TRACE -O3 -Wall -Wextra -std=c++17 code/paired_grid.cpp -lgmpxx -lgmp -o .work/compare
timeout 1200 .work/compare 262144 16 52 >.work/reference.csv
cmp .work/reference.csv code/receipts/reference.csv
python3 -I -B -S code/compare.py
