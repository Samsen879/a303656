#!/bin/bash
# Here: bash code/curve.sh
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 1500000
g++ -O3 -Wall -Wextra -std=c++17 code/blocked.cpp -o .work/curve
timeout 600 .work/curve curve >.work/curve.txt
timeout 600 .work/curve | cmp - code/receipts/blocked.csv
head -n1 .work/curve.txt
