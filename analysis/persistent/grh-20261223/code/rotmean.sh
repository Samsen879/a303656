#!/bin/bash
# From here: bash code/rotmean.sh 2 46
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 3200000
name=".work/rotmean_$1_$2"
g++ -std=c++17 -O3 -Wall -Wextra code/rotmean.cpp -lgmpxx -lgmp -o "$name"
timeout 6600 "$name" "$@" >"$name.csv" 2>"$name.log"
tail -1 "$name.log"
tail -1 "$name.csv"
sha256sum "$name.csv"
wc -c "$name.csv"
