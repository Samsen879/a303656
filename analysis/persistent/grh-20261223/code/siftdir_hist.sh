#!/bin/bash
# Replay from here: TMPDIR="$PWD/.work" bash code/siftdir_hist.sh
set -euo pipefail
ulimit -c 0
ulimit -v 1048576
export TMPDIR="$PWD/.work"
mkdir -p "$TMPDIR"
g++ -O3 -std=c++17 code/siftdir_hist.cpp -lgmpxx -lgmp -o "$TMPDIR/siftdir_hist"
timeout 7200 "$TMPDIR/siftdir_hist" "$@"
