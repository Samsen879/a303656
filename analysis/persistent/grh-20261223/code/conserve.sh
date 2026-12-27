#!/bin/bash
# From here: bash code/conserve.sh 15015 251 24 4
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 510000
name=".work/conserve_$1_$2_$3_$4"
g++ -std=c++17 -O3 -Wall -Wextra code/conserve.cpp -lgmpxx -lgmp -o "$name"
timeout 8500 "$name" "$@" >"$name.csv" 2>"$name.log"
tail -2 "$name.log"
tail -1 "$name.csv"
