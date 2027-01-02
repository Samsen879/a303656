#!/bin/bash
# Replay: TMPDIR="$PWD/.work" bash code/siftcross_block.sh
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 610000
ulimit -c 0
out="$TMPDIR/siftcross_block.$$"
trap 'rm -f "$out"' EXIT
g++ -std=c++17 -O3 -Wall -Wextra code/siftcross_block.cpp -lgmpxx -lgmp -o "$out"
timeout 7200 "$out"
