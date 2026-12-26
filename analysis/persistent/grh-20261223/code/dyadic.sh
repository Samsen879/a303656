#!/bin/bash
# Here: bash code/dyadic.sh
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
g++ -O3 -std=c++17 -Wall -Wextra code/dyadic.cpp -lgmpxx -lgmp -o .work/dyadic
.work/dyadic 16 3 9 32 >.work/dyadic_small.csv
timeout 1800 .work/dyadic 18 16 800 240 >.work/dyadic.csv
cmp .work/dyadic.csv code/receipts/dyadic.csv
python3 -I -B -S code/dyadic_check.py
