#!/bin/bash
# Here: bash code/rowsold.sh 0 32
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 400000
f=.work/rowsold_$1_$2
g++ -O3 -std=c++17 -Wall -Wextra -DROW_SPLIT -DBRIDGE_FRAMES code/oldprice.cpp -lzstd -o "$f"
timeout 8500 "$f" "$@" >"$f.fees" 2>"$f.log"
tail -1 "$f.log"
tail -4 "$f.fees"
