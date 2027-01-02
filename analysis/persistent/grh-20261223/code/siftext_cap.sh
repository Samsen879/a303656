#!/bin/bash
# Replay from here: TMPDIR="$PWD/.work" bash code/siftext_cap.sh
set -euo pipefail
export TMPDIR="$PWD/.work"
mkdir -p "$TMPDIR"
ulimit -v 700000
ulimit -c 0
out="$TMPDIR/siftext_cap.bin"
g++ -std=c++17 -O3 -Wall -Wextra code/siftext_cap.cpp -o "$out" -lgmpxx -lgmp
timeout 9600 "$out"
