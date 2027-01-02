#!/bin/bash
# Here: bash code/variance.sh
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 1048576
g++ -std=c++17 -O3 -Wall -Wextra code/variance.cpp -lgmpxx -lgmp -o .work/variance
timeout 7800 .work/variance 20261227 16 50000 0 8 0 >.work/variance.csv 2>.work/variance.log
python3 -I -B -S code/variance.py .work/variance.csv >.work/variance.txt
cmp .work/variance.txt code/receipts/variance.txt
