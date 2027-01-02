#!/bin/bash
# Here: bash code/hgfull.sh 17 1 362 0
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 430000
suffix="$1_$2_$3_$4"
f=".work/hgfull_$suffix"
g++ -std=c++17 -O3 -Wall -Wextra code/hgfull.cpp -lgmpxx -lgmp -o "$f"
timeout 9400 "$f" "$@" "code/receipts/hgfloor_$suffix.csv" >"$f.txt" 2>"$f.log"
tail -1 "$f.log"
cat "$f.txt"
