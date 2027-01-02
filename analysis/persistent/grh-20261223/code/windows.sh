#!/bin/bash
# Replay here after bash code/regen.sh: bash code/windows.sh
set -eu
mkdir -p .work code/receipts
export TMPDIR="$PWD/.work"
g++ -O3 -std=c++17 -fopenmp -Wall -Wextra code/windows.cpp -o .work/windows
python3 -I -B -S code/windows.py test
timeout 6500 .work/windows .work/full4.bin 10000000 4000000000 23 16 0 3 > .work/dyad.csv
python3 -I -B -S code/windows.py check .work/dyad.csv
cmp .work/dyad.csv code/receipts/dyad.csv
