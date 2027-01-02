#!/bin/bash
# From here: TMPDIR="$PWD/.work" bash code/bridgesift_high.sh 427 9973
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 550000
ulimit -c 0
ticks="${1:-427}"
last="${2:-9973}"
name=".work/bridgesift_high_${ticks}_${last}"
g++ -std=c++17 -Wall -Wextra -O3 code/bridgesift_high.cpp -lgmpxx -lgmp -o "$name"
timeout 9600 "$name" "$ticks" "$last" 0 -11 11 -13 13 143 -17 17 187 221 -19 19 209 247 323 -23 23 253 299 391 437 > "$name.csv" 2> "$name.log"
grep '^mod ' "$name.log" > "$name.norm"
cat "$name.csv"
