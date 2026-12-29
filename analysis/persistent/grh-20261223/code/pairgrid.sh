#!/bin/bash
# Here: bash code/pairgrid.sh 3094132 200 2 0 8
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 1048576
n=".work/pairgrid_$1_$2_$3_$4_$5"
g++ -O3 -std=c++17 -Wall -Wextra code/pairgrid.cpp -lgmpxx -lgmp -o "$n"
timeout 9000 "$n" "$@" "$n.samples" >"$n.csv" 2>"$n.log"
wc -lc "$n.csv" "$n.samples"
tail -n2 "$n.log"
