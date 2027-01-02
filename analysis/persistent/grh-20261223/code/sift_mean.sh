#!/bin/bash
# Here: bash code/sift_mean.sh
set -euo pipefail
export TMPDIR="$PWD/.work"
mkdir -p .work
g++ -O3 -std=c++17 -Wall -Wextra code/sift_mean.cpp -lgmpxx -lgmp -o .work/sift_mean
.work/sift_mean 53 2 13 17 23 31 >.work/sift_small.csv
timeout 1800 .work/sift_mean 30000000 16 2500 50000 1300000 7000000 >.work/sift_final.csv
cmp .work/sift_final.csv code/receipts/sift_final.csv
python3 -I -B -S code/sift_mean.py
