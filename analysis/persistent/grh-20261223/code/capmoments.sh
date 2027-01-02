#!/bin/bash
# Here: bash code/capmoments.sh 105 137 4 40 7 2 18
set -euo pipefail
ulimit -v 1850000
mkdir -p .work
export TMPDIR="$PWD/.work"
f=.work/capmoments_$1_$2_$3_$4_$5_$6_$7
g++ -std=c++17 -Wall -Wextra -O3 -march=native -msse2 -mfpmath=sse -ffp-contract=off -fno-fast-math -frounding-math code/capmoments.cpp -lgmpxx -lgmp -o "$f"
python3 -I -B -S code/siftranges.py "$2" "$3" >"$f.in"
timeout 9100 "$f" "$@" < "$f.in" >"$f.csv" 2>"$f.log"
tail -n1 "$f.log"
if test -e "code/receipts/${f##*/}.csv";then cmp "$f.csv" "code/receipts/${f##*/}.csv";fi
