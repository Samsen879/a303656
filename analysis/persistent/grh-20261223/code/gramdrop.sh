#!/bin/bash
# Here: TMPDIR="$PWD/.work" bash code/gramdrop.sh | cmp - code/receipts/gramdrop.txt
set -euo pipefail
export TMPDIR="$PWD/.work"
mkdir -p "$TMPDIR"
ulimit -c 0
ulimit -v 220000
g++ -std=c++17 -O3 -Wall -Wextra code/gramdrop.cpp -o "$TMPDIR/gramdrop"
timeout 1200 "$TMPDIR/gramdrop"
