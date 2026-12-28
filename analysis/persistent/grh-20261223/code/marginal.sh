#!/bin/bash
# Here: bash code/marginal.sh 256 257 0 3 3 0
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 1660000
name=".work/margin$1_$2_$3_$4_$5_$6"
g++ -std=c++17 -O3 -Wall -Wextra -fopenmp code/marginal.cpp -lzstd -lgmpxx -lgmp -o "$name"
timeout 9300 "$name" "$@" >"$name.csv" 2>"$name.log" || { tail -3 "$name.log";exit 1; }
tail -2 "$name.log"
