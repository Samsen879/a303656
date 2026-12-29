#!/bin/bash
# Here: bash code/splitvariance.sh 0 32
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 1100000
f=.work/splitvariance_$1_$2
g++ -O3 -std=c++17 -Wall -Wextra -DBRIDGE_FRAMES code/splitvariance.cpp -lzstd -o "$f"
timeout 8000 "$f" "$@" >"$f.txt" 2>"$f.log"
tail -n1 "$f.log"
tail -n3 "$f.txt"
