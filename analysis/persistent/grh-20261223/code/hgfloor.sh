#!/bin/bash
# Here: bash code/hgfloor.sh 17 1 362 0
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 470000
f=.work/hgfloor_$1_$2_$3_$4
g++ -std=c++17 -O3 -Wall -Wextra code/hgfloor.cpp -lgmpxx -lgmp -o "$f"
timeout 9300 "$f" "$@" >"$f.csv" 2>"$f.log"
tail -1 "$f.log"
tail -1 "$f.csv"
