#!/bin/bash
# Replay from here: TMPDIR="$PWD/.work" bash code/siftreal_audit.sh
set -euo pipefail
export TMPDIR="$PWD/.work"
mkdir -p "$TMPDIR"
ulimit -v 700000
ulimit -c 0
out="$TMPDIR/siftreal_audit.bin"
g++ -std=c++17 -O3 -mpopcnt -Wall -Wextra -DSIFTREAL_AUDIT code/siftreal.cpp -o "$out" -lgmpxx -lgmp
timeout 600 python3 -I -B -S code/siftreal_audit.py "$out"
g++ -std=c++17 -O3 -mpopcnt -Wall -Wextra code/siftreal_mul.cpp -o "$TMPDIR/siftreal_mul.bin" -lgmpxx -lgmp
timeout 300 "$TMPDIR/siftreal_mul.bin"
