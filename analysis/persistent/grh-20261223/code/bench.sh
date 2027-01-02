#!/bin/bash
# Here: bash code/bench.sh 128 3 1 16
set -euo pipefail
export TMPDIR="$PWD/.work"
g++ -std=c++17 -Wall -Wextra -fopenmp -O3 code/bench.cpp -lzstd -o .work/bench
timeout 1200 .work/bench "$@"
