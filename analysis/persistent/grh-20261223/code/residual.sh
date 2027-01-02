#!/bin/bash
# Here: bash code/residual.sh
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 1048576
g++ -std=c++17 -O3 -Wall -Wextra code/residual.cpp -lgmpxx -lgmp -o .work/residual
timeout 8300 .work/residual 121926 80000 16 8 >.work/residual.csv 2>.work/residual.log
python3 -I -B -S code/residual.py .work/residual.csv >.work/residual.txt
cmp .work/residual.txt code/receipts/residual.txt
