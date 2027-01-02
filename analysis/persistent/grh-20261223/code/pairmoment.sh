#!/bin/bash
# Here: bash code/pairmoment.sh 0 32
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 1000000
name=".work/moment_$1_$2"
g++ -std=c++17 -DBRIDGE_FRAMES -O3 -Wall -Wextra code/pairmoment.cpp -lzstd -o "$name"
timeout 9900 "$name" "$@" >"$name.csv" 2>"$name.log"
head -n2 "$name.csv"
tail -n1 "$name.log"
