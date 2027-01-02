#!/bin/bash
# Replay from here: TMPDIR="$PWD/.work" bash code/siftreal.sh 241 503
set -euo pipefail
export TMPDIR="$PWD/.work"
mkdir -p "$TMPDIR"
ulimit -v 700000
ulimit -c 0
out="$TMPDIR/siftreal.bin"
g++ -std=c++17 -O3 -mpopcnt -Wall -Wextra code/siftreal.cpp -o "$out" -lgmpxx -lgmp
timeout 9200 "$out" "$@"
