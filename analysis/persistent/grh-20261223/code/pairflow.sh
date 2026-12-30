#!/bin/bash
# Here: bash code/pairflow.sh 40 2 24 128 1
set -euo pipefail
ulimit -v 2100000
export TMPDIR="$PWD/.work"
f=".work/pairflow_$1_$2_$3_$4_$5"
g++ -std=c++17 -O3 -Wall -Wextra -march=native -msse2 -mfpmath=sse -ffp-contract=off -fno-fast-math -frounding-math code/pairflow.cpp -lgmpxx -lgmp -o "$f"
timeout 8800 "$f" "$@" >"$f.csv" 2>"$f.log"
tail -n2 "$f.log"
if test -f "code/receipts/${f##*/}.csv";then cmp "$f.csv" "code/receipts/${f##*/}.csv";fi
