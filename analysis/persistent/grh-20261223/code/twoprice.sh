#!/bin/bash
# Here: bash code/twoprice.sh 0 1 10500000
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 450000
n=.work/twoprice_$1_$2_$3
g++ -std=c++17 -O3 -Wall -Wextra -DBRIDGE_FRAMES code/twoprice.cpp -lzstd -lgmpxx -lgmp -o "$n"
timeout 8400 "$n" "$@" >"$n.txt" 2>"$n.log"
tail -1 "$n.log"
tail -1 "$n.txt"
