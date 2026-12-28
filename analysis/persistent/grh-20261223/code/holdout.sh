#!/bin/bash
# Here: bash code/holdout.sh 256 257 sample
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 450000
name=.work/holdout_$1_$2_$3
g++ -O3 -Wall -Wextra -std=c++17 -march=native code/holdout.cpp -o "$name" 2>"$name".build
test ! -s "$name".build || tail -n3 "$name".build
timeout 9600 "$name" "$@" >"$name.txt" 2>"$name.log"
tail -1 "$name.log"
wc -lc "$name.txt"
