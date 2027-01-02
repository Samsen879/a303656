#!/bin/bash
# Replay from here: TMPDIR="$PWD/.work" bash code/siftcost.sh
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 1240000
ulimit -c 0
mkdir -p "$TMPDIR"
g++ -O3 -std=c++17 code/siftcost.cpp -lgmpxx -lgmp -o "$TMPDIR/siftcost"
timeout 7200 "$TMPDIR/siftcost"
