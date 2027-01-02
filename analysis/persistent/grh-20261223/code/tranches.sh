#!/bin/bash
# Here: bash code/tranches.sh
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 1048576
g++ -DCOST_SLICES -O3 -std=c++17 -Wall -Wextra code/dyadic.cpp -lgmpxx -lgmp -o .work/tranches
timeout 3000 .work/tranches 18 16 2048 240 .work/top_sums.csv >.work/again_dyadic.csv
cmp .work/again_dyadic.csv code/receipts/dyadic_ext.csv
cmp .work/top_sums.csv code/receipts/top_sums.csv
python3 -I -B -S code/tranches.py
