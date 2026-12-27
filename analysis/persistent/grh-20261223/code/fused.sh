#!/bin/bash
# From here: bash code/fused.sh 512 2 3
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
name=".work/fused0_$1_$2_$3"
g++ -std=c++17 -Wall -Wextra -O3 -fopenmp -DBRIDGE_FRAMES -DBRIDGE_LOW=16 -DBRIDGE_FUSED code/low.cpp -lzstd -o "$name"
timeout 10080 "$name" 0 "$@" >"$name.csv" 2>"$name.log"
tail -1 "$name.log"
