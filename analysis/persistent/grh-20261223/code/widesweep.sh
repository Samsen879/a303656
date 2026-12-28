#!/bin/bash
# Here: bash code/widesweep.sh 1024 2 0 1 21
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 6700000
name=".work/raw${1}_${2}_part${3}of${4}"
g++ -O3 -fopenmp -Wall -Wextra -std=c++17 code/widesweep.cpp -lzstd -o "$name"
timeout 9100 "$name" "$@" >"$name.csv" 2>"$name.log" || { tail -n5 "$name.log";exit 1; }
tail -n1 "$name.log"
