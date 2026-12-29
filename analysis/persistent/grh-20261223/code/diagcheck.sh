#!/bin/bash
# Here: bash code/diagcheck.sh 1024 3072 0 8
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 524288
name=.work/diagcheck_$1_$2_$3_$4
g++ -std=c++17 -O3 -Wall -Wextra -fopenmp code/diagcheck.cpp -lzstd -o "$name"
timeout 6400 "$name" "$@" > "$name.txt" 2> "$name.log"
tail -n1 "$name.log"
