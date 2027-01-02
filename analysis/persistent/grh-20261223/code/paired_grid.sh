#!/bin/bash
# Here: bash code/paired_grid.sh
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 1048576
g++ -O3 -Wall -Wextra -std=c++17 code/paired_grid.cpp -lgmpxx -lgmp -o .work/paired_grid
.work/paired_grid 1024 3 11 >.work/paired_toy.csv
timeout 1200 .work/paired_grid 262144 16 52 >.work/paired_grid.csv
cmp .work/paired_grid.csv code/receipts/paired_grid.csv
python3 -I -B -S code/paired_grid.py
