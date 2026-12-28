#!/bin/bash
# Here: bash code/directrow.sh 256 1024 0 4 0
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 2440000
name=".work/directrow$1_$2_$3_$4_$5"
g++ -std=c++17 -O3 -Wall -Wextra -fopenmp code/directrow.cpp -lzstd -o "$name"
timeout 9400 "$name" "$@" >"$name.csv" 2>"$name.log" || { tail -3 "$name.log";exit 1; }
tail -2 "$name.log"
