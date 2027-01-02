#!/bin/bash
# Here: bash code/orderrow.sh 256 1024 5
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 1560000
name=".work/row$1_$2_$3"
g++ -std=c++17 -O3 -Wall -Wextra -fopenmp code/orderrow.cpp -lzstd -o "$name"
timeout 9100 "$name" "$@" >"$name.csv" 2>"$name.log" || { tail -3 "$name.log";exit 1; }
tail -2 "$name.log"
