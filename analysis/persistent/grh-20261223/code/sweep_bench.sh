#!/bin/bash
# Here: bash code/sweep_bench.sh 128 3 8 12 16 20 26
set -euo pipefail
export TMPDIR="$PWD/.work"
g++ -std=c++17 -O3 -Wall -Wextra -fopenmp code/sweep_bench.cpp -lzstd -o .work/sweepbench
timeout 2100 .work/sweepbench "$@"
