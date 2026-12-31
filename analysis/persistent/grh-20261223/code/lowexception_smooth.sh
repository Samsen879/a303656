#!/bin/bash
# Replay: bash code/lowexception_smooth.sh full
set -euo pipefail
ulimit -c 0
ulimit -v 860160
export TMPDIR="$PWD/.work" OMP_NUM_THREADS=1
f=.work/lowexception_smooth
g++ -std=c++17 -O3 -Wall -Wextra code/lowexception_smooth.cpp -lgmpxx -lgmp -o "$f"
timeout 9000 "$f" "$@"
