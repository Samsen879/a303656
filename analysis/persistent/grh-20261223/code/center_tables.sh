#!/bin/bash
# Here: bash code/center_tables.sh
set -euo pipefail
export TMPDIR="$PWD/.work"
mkdir -p .work
for s in independent concentrated; do
    g++ -O3 -std=c++17 -Wall -Wextra code/$s.cpp -lgmpxx -lgmp -o .work/$s
    .work/$s 61 9 17 >.work/"$s"_small.csv
done
timeout 900 .work/independent 30000000 64 80 >.work/independent30.csv
timeout 900 .work/concentrated 2000000 32 80 >.work/concentrated.csv
for i in independent30 concentrated; do
    cmp .work/$i.csv code/receipts/$i.csv
done
python3 -I -B -S code/center_tables.py
