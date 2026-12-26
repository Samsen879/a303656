#!/bin/bash
# Here: bash code/probe.sh
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 1048576
g++ -O3 -std=c++17 -Wall -Wextra code/probe.cpp -lgmpxx -lgmp -o .work/probe
timeout 7600 .work/probe 271223 16 150000 0 8 0 >.work/probe.csv 2>.work/probe.log
python3 -I -B -S code/probe.py .work/probe.csv >.work/probe.txt
cmp code/receipts/probe.txt .work/probe.txt
