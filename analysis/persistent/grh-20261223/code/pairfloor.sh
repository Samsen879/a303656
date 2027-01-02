#!/bin/bash
# Here: bash code/pairfloor.sh 40 8 24
set -euo pipefail
ulimit -v 700000
export TMPDIR="$PWD/.work"
f=.work/pairfloor_$1_$2_$3
g++ -std=c++17 -O3 -Wall -Wextra -march=native -msse2 -mfpmath=sse -ffp-contract=off -fno-fast-math -frounding-math code/pairfloor.cpp -lgmpxx -lgmp -o "$f"
timeout 8700 "$f" "$@" >"$f.csv" 2>"$f.log"
tail -n1 "$f.log"
if test -f "code/receipts/${f##*/}.csv";then cmp "$f.csv" "code/receipts/${f##*/}.csv";fi
