#!/bin/bash
# Here: bash code/cost39.sh 2 1 0 3 1 18
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
name=".work/cost$1_$2_$3_$4"
g++ -std=c++17 -Wall -Wextra -O3 -fopenmp -DBRIDGE_FRAMES code/cost39.cpp -lzstd -o "$name"
timeout 9800 "$name" "$@" >"$name.csv" 2>"$name.log"
tail -2 "$name.log"
