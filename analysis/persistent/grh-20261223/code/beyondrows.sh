#!/bin/bash
# Here: bash code/beyondrows.sh 0 32
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 450000
n=.work/beyondrows_$1_$2
g++ -std=c++17 -Wall -Wextra -O3 -DBRIDGE_FRAMES code/beyondrows.cpp -lzstd -o "$n"
timeout 7200 "$n" "$@" >"$n.txt" 2>"$n.log"
tail -n1 "$n.log"
tail -n1 "$n.txt"
sha256sum "$n.txt" >"$n.sha256"
