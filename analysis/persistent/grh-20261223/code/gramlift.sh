#!/bin/bash
# Here: TMPDIR="$PWD/.work" bash code/gramlift.sh | cmp - code/receipts/gramlift.txt
set -euo pipefail
export TMPDIR="$PWD/.work"
mkdir -p "$TMPDIR"
ulimit -v 220000
ulimit -c 0
g++ -std=c++17 -O3 -Wall -Wextra code/gramlift.cpp -o "$TMPDIR/gramlift"
timeout 1200 "$TMPDIR/gramlift"
