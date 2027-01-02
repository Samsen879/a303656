#!/bin/bash
# Here: bash code/sweep_local.sh
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
g++ -std=c++17 -O3 -fopenmp -Wall -Wextra -fsanitize=undefined -fno-sanitize-recover=all code/sweep_local.cpp -lzstd -o .work/sweep_local
timeout 480 .work/sweep_local
