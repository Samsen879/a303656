#!/bin/bash
# From here: bash code/memory.sh 256 257 20 997
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
name=".work/ram$1_$2_$3_$4"
g++ -std=c++17 -O3 -Wall -Wextra -fopenmp -DBRIDGE_FRAMES code/memory.cpp -lzstd -o "$name"
timeout 10080 "$name" "$@" >"$name.csv" 2>"$name.log"
tail -1 "$name.log"
