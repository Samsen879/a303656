#!/bin/bash
# Here: bash code/pairmove.sh 40 4 20 5 9 13
set -euo pipefail
ulimit -v 1100000
export TMPDIR="$PWD/.work"
f=.work/pairmove_$1_$2_$3_$4_$5_$6
g++ -std=c++17 -O3 -Wall -Wextra -march=native -msse2 -mfpmath=sse -ffp-contract=off -fno-fast-math -frounding-math code/pairmove.cpp -lgmpxx -lgmp -o "$f"
timeout 8700 "$f" "$@" >"$f.csv" 2>"$f.log"
tail -n1 "$f.log"
if test -f "code/receipts/${f##*/}.csv";then cmp "$f.csv" "code/receipts/${f##*/}.csv";fi
