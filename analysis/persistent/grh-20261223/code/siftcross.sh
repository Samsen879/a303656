#!/bin/bash
# Replay: TMPDIR="$PWD/.work" bash code/siftcross.sh
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 610000
ulimit -c 0
out="$TMPDIR/siftcross.$$"
trap 'rm -f "$out"' EXIT
g++ -std=c++17 -O3 -Wall -Wextra code/siftcross.cpp -lgmpxx -lgmp -o "$out"
timeout 7200 "$out"
