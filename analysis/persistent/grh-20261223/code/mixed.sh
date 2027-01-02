#!/bin/bash
# Here: bash code/mixed.sh 8 4 0 4 2 20
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
name=".work/mixed$1_$2_$3_$4"
g++ -std=c++17 -Wall -Wextra -O3 -fopenmp -DBRIDGE_FRAMES -DMIXED_BILL code/cost39.cpp -lzstd -lgmpxx -lgmp -o "$name"
timeout 9800 "$name" "$@" >"$name.csv" 2>"$name.log"
tail -2 "$name.log"
