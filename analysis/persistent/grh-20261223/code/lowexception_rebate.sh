#!/bin/bash
# Replay here: bash code/lowexception_rebate.sh 17 23
set -euo pipefail
ulimit -c 0
ulimit -v 860160
export TMPDIR="$PWD/.work" OMP_NUM_THREADS=1
f=.work/lowexception_rebate
g++ -O3 -Wall -Wextra -std=c++17 code/lowexception_rebate.cpp -lgmpxx -lgmp -o "$f"
timeout 7200 "$f" "$@"
