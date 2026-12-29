#!/bin/bash
# Here: bash code/colorrows.sh 0 1 10500000
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 450000
n=.work/colorrows_$1_$2_$3
g++ -std=c++17 -O3 -Wall -Wextra -DBRIDGE_FRAMES code/colorrows.cpp -lzstd -o "$n"
timeout 8900 "$n" "$@" >"$n.txt" 2>"$n.log"
tail -n1 "$n.log"
tail -n1 "$n.txt"
