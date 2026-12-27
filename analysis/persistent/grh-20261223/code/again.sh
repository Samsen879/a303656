#!/bin/bash
# From here: bash code/again.sh 0 256 32 4096 32
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
name=".work/again$1_$2_$3_$4_$5"
ulimit -v 1500000
g++ -std=c++17 -O3 -Wall -Wextra -Wno-unused-function -DBRIDGE_FRAMES code/again.cpp -lzstd -o "$name"
timeout 9900 "$name" "$@" >"$name.csv" 2>"$name.log"
tail -1 "$name.log"
