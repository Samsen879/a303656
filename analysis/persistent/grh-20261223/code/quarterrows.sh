#!/bin/bash
# Here: bash code/quarterrows.sh 0 1 10500000
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 450000
n=.work/quarterrows_$1_$2_$3
g++ -std=c++17 -Wall -Wextra -O3 -DBRIDGE_FRAMES code/quarterrows.cpp -lzstd -o "$n"
timeout 8100 "$n" "$@" >"$n.txt" 2>"$n.log"
tail -n1 "$n.log"
tail -n1 "$n.txt"
