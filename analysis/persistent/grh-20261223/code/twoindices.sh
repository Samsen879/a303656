#!/bin/bash
# From here: bash code/twoindices.sh 0 256
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
name=".work/twoindices$1_$2"
g++ -std=c++17 -O3 -Wall -Wextra -DBRIDGE_FRAMES code/twoindices.cpp -lzstd -o "$name"
timeout 6300 "$name" "$1" "$2" >"$name.csv" 2>"$name.log"
tail -2 "$name.log"
tail -1 "$name.csv"
