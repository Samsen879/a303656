#!/bin/bash
# Here: bash code/ordbins.sh 0 32
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 600000
name=".work/ordbins_$1_$2"
g++ -std=c++17 -DBRIDGE_FRAMES -O3 -Wall -Wextra code/ordbins.cpp -lzstd -o "$name"
timeout 9000 "$name" "$@" >"$name.csv" 2>"$name.log"
tail -n1 "$name.log"
wc -lc "$name.csv"
