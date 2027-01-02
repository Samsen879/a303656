#!/bin/bash
# Replay: bash code/lowexception_near.sh 37 241 12 24 21
set -euo pipefail
ulimit -c 0
ulimit -v 860160
export TMPDIR="$PWD/.work" OMP_NUM_THREADS=1
f=.work/lowexception_near
g++ -std=c++17 -O3 -Wall -Wextra code/lowexception_near.cpp -o "$f"
timeout 9000 "$f" "$@"
