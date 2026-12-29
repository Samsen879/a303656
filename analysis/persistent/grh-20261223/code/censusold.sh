#!/bin/bash
# Here: bash code/censusold.sh 128 192
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 450000
name=.work/censusold_$1_$2
g++ -O3 -std=c++17 -Wall -Wextra -DBRIDGE_FRAMES code/censusold.cpp -lzstd -o "$name"
timeout 2400 "$name" "$@" "$name.bin" >"$name.txt" 2>"$name.log"
sha256sum "$name.bin" >"$name.census"
tail -n1 "$name.log"
cat "$name.txt" "$name.census"
