#!/bin/bash
# Here: bash code/capacity.sh
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
g++ -O3 -std=c++17 -Wall -Wextra code/dyadic.cpp -lgmpxx -lgmp -o .work/dyadic
timeout 1800 .work/dyadic 18 16 2048 240 >.work/dyadic_ext.csv
cmp .work/dyadic_ext.csv code/receipts/dyadic_ext.csv
python3 -I -B -S code/capacity.py
