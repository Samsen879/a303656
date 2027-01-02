#!/bin/bash
# Here: bash code/triad.sh 0 8
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 900000
name=".work/triad_$1_$2"
g++ -std=c++17 -DBRIDGE_FRAMES -O3 -Wall -Wextra code/triad.cpp -lzstd -lgmpxx -lgmp -o "$name"
time timeout 9900 "$name" "$@" >"$name.csv" 2>"$name.log"
head -n2 "$name.csv"
tail -n1 "$name.log"
