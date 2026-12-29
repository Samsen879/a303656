#!/bin/bash
# Here: bash code/sharedtrue.sh 4096
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 1250000
name=".work/sharedtrue$1"
g++ -Wall -Wextra -O3 -std=c++17 code/sharedtrue.cpp -lzstd -lgmpxx -lgmp -o "$name"
timeout 5500 "$name" "$1" >"$name.txt" 2>"$name.log"
tail -n2 "$name.log"
