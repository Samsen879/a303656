#!/bin/bash
# Here: bash code/slopecells.sh 226 6 0 6 24
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 700000
dir=.work/slopecells_$1_$2_$3_$4_$5
if [[ ${6:-0} == 1 ]]; then dir=${dir}_match; fi
g++ -std=c++17 -DSLOPE_GRID -DGRID_THROUGH=54 -O3 -frounding-math -ffp-contract=off -Wall -Wextra code/linegrid.cpp -o "$dir"
timeout 600 python3 -I -B -S -u code/slopegrid.py "$@" >"$dir.in"
timeout 1800 "$dir" <"$dir.in" >"$dir.txt" 2>"$dir.log"
wc -lc "$dir.txt"
