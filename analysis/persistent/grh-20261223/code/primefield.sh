#!/bin/bash
# From this directory: bash code/primefield.sh 0 4
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 650000
name=".work/primefield_$1_$2"
g++ -std=c++17 -DBRIDGE_FRAMES -O3 -Wall -Wextra code/primefield.cpp -lzstd -o "$name"
timeout 9300 "$name" "$@" >"$name.csv" 2>"$name.log"
head -n2 "$name.csv"
tail -n1 "$name.log"
