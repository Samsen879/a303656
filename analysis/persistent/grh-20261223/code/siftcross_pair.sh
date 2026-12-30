#!/bin/bash
# Replay: TMPDIR="$PWD/.work" bash code/siftcross_pair.sh
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 610000
ulimit -c 0
out="$TMPDIR/siftcross_pair.$$"
trap 'rm -f "$out"' EXIT
g++ -std=c++17 -O3 -Wall -Wextra code/siftcross_pair.cpp -lgmpxx -lgmp -o "$out"
timeout 7200 "$out" "$@"
