#!/bin/bash
# Replay from here: TMPDIR="$PWD/.work" bash code/siftreal_tail.sh 9973
set -euo pipefail
export TMPDIR="$PWD/.work"
mkdir -p "$TMPDIR"
ulimit -v 700000
ulimit -c 0
out="$TMPDIR/siftreal_tail.bin"
g++ -std=c++17 -O3 -Wall -Wextra code/siftreal_tail.cpp -o "$out" -lgmpxx -lgmp
timeout 9200 "$out" "$@"
