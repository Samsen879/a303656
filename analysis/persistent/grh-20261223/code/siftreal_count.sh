#!/bin/bash
# Replay here: TMPDIR="$PWD/.work" bash code/siftreal_count.sh
set -euo pipefail
export TMPDIR="$PWD/.work"
mkdir -p "$TMPDIR"
ulimit -v 700000
ulimit -c 0
out="$TMPDIR/siftreal_count.bin"
g++ -std=c++17 -O3 -Wall -Wextra code/siftreal_count.cpp -o "$out" -lgmpxx -lgmp
timeout 1200 "$out"
