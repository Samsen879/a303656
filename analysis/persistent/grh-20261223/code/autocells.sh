#!/bin/bash
# Here: bash code/autocells.sh 236 6
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 700000
dir=.work/autocells_$1_$2
g++ -std=c++17 -DGRID_THROUGH=54 -O3 -frounding-math -ffp-contract=off -Wall -Wextra code/linegrid.cpp -o "$dir"
timeout 2800 python3 -I -B -S -u code/autocells.py "$1" "$2" "$dir" >"$dir.txt" 2>"$dir.log"
wc -lc "$dir.txt"
