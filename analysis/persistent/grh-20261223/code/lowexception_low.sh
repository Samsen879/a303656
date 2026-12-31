#!/bin/bash
# Replay here: bash code/lowexception_low.sh 41 241 40 46
set -euo pipefail
ulimit -c 0
ulimit -v 860160
export TMPDIR="$PWD/.work" OMP_NUM_THREADS=1
f=.work/lowexception_low
g++ -std=c++17 -O3 -Wall -Wextra code/lowexception_low.cpp -o "$f"
timeout 9000 "$f" "$@"
