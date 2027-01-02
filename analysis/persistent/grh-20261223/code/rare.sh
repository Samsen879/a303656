#!/bin/bash
# From here: bash code/rare.sh 0 256
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
name=".work/rare$1_$2"
g++ -std=c++17 -O3 -Wall -Wextra -DBRIDGE_FRAMES code/rare.cpp -lzstd -o "$name"
timeout 8500 "$name" "$1" "$2" >"$name.csv" 2>"$name.log"
sha256sum "$name.pack" >"$name.sha256"
tail -1 "$name.log"
