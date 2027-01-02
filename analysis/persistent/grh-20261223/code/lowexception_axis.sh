#!/bin/bash
# Replay: bash code/lowexception_axis.sh 255 1 256
set -euo pipefail
ulimit -c 0
ulimit -v 860160
export TMPDIR="$PWD/.work" OMP_NUM_THREADS=1
f=.work/lowexception_axis
g++ -std=c++17 -Wall -Wextra -O3 code/lowexception_axis.cpp -lgmpxx -lgmp -o "$f"
timeout 9000 "$f" "$@"
