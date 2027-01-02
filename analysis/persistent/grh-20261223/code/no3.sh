#!/bin/bash
# Here: bash code/no3.sh 256 2 20
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 1400000
name=".work/no3_$1_$2_$3"
g++ -std=c++17 -Wall -Wextra -O3 -DBRIDGE_FRAMES code/no3.cpp -lzstd -o "$name"
timeout 9300 "$name" "$@" >"$name.csv" 2>"$name.log"
tail -2 "$name.log"
