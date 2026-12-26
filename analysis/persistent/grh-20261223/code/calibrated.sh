#!/bin/bash
# Here: bash code/calibrated.sh
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 524288
g++ -O3 -DCALIBRATED -std=c++17 -Wall -Wextra code/mainterm.cpp -lgmpxx -lgmp -o .work/calibrated
.work/calibrated 127 10 38 >.work/caltoy.csv
python3 -I -B -S code/calibrated.py .work/caltoy.csv
timeout 2700 .work/calibrated 262144 10 120 >.work/calibrated.csv
cmp .work/calibrated.csv code/receipts/calibrated.csv
python3 -I -B -S code/calibrated.py
