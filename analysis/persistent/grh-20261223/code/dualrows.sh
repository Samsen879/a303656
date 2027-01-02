#!/bin/bash
# Here: bash code/dualrows.sh 0 32 0
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 450000
n=.work/dualrows_$1_$2_$3
g++ -std=c++17 -O3 -Wall -Wextra -DBRIDGE_FRAMES code/dualrows.cpp -lzstd -o "$n"
timeout 8900 "$n" "$@" >"$n.txt" 2>"$n.log"
tail -n1 "$n.log"
tail -n1 "$n.txt"
