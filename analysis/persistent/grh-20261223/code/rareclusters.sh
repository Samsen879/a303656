#!/bin/bash
# From here: bash code/rareclusters.sh 0 256
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 2400000
name=".work/rareclusters$1_$2"
g++ -std=c++17 -O3 -Wall -Wextra -DBRIDGE_FRAMES code/rareclusters.cpp -lzstd -o "$name"
timeout 600 "$name" "$1" "$2" >"$name.csv"
grep '^cluster' "$name.csv"
