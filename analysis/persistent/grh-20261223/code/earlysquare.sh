#!/bin/bash
# Here: bash code/earlysquare.sh 0 32 0
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 1120000
n=.work/earlysquare_$1_$2_$3
g++ -std=c++17 -O3 -Wall -Wextra -DBRIDGE_FRAMES code/earlysquare.cpp -lgmpxx -lgmp -lzstd -o "$n"
timeout 8900 "$n" "$@" >"$n.txt" 2>"$n.log"
tail -n1 "$n.log"
grep '^window' "$n.txt"
