#!/bin/bash
# Here: bash code/rowcheck.sh
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 1600000
g++ -std=c++17 -O3 -Wall -Wextra -fopenmp -DROWCHECK code/orderrow.cpp -lzstd -o .work/rowcheck
.work/rowcheck 256 257 5 >.work/rowcheck.csv
python3 -I -B -S code/rowcheck.py .work/rowcheck.csv
