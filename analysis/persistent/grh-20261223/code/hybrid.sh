#!/bin/bash
# Here: bash code/hybrid.sh
set -euo pipefail
export TMPDIR="$PWD/.work"
mkdir -p .work
g++ -O3 -std=c++17 -DANGLE_TERMS -Wall -Wextra code/sift_mean.cpp -lgmpxx -lgmp -o .work/angles
timeout 900 .work/angles 2000000 8 2500 50000 1300000 1550000 >.work/angles.csv
cmp .work/angles.csv code/receipts/equal.csv
python3 -I -B -S code/hybrid.py
