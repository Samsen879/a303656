#!/bin/bash
# Here: bash code/matchcells.sh 226 5 4
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 700000
d=${4:-5}
dir=.work/matchcells_$1_$2_$3_$d
g++ -std=c++17 -DSLOPE_GRID -DGRID_THROUGH=48 -O3 -frounding-math -ffp-contract=off -Wall -Wextra code/linegrid.cpp -o "$dir"
timeout 3800 python3 -I -B -S -u code/matchcells.py "$1" "$2" "$3" "$d" "$dir" >"$dir.txt" 2>"$dir.log"
wc -lc "$dir.txt"
