#!/bin/bash
# Here: bash code/rangesquare.sh 3072 2 0 1
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
name=".work/rangesquare_$1_$2_$3_$4"
g++ -std=c++17 -O3 -Wall -Wextra -fopenmp -march=native code/rangesquare.cpp -lzstd -o "$name"
timeout 9520 "$name" "$@" >"$name.csv" 2>"$name.log"
tail -1 "$name.log"
head -4 "$name.csv"
