#!/bin/bash
# Here: bash code/avgdata.sh 0 256
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 1400000
name=".work/avgdata$1_$2"
g++ -std=c++17 -O3 -Wall -Wextra -DBRIDGE_FRAMES code/avgdata.cpp -lzstd -o "$name"
timeout 600 "$name" "$@" | tee "$name.txt"
