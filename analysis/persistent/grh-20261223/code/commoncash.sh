#!/bin/bash
# Here: bash code/commoncash.sh 0 32 0
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 420000
f=".work/commoncash_$1_$2_$3"
g++ -O3 -std=c++17 -Wall -Wextra -DBRIDGE_FRAMES -DJOINT_SHORT code/logcash.cpp -lgmpxx -lgmp -lzstd -o "$f"
timeout 8900 "$f" "$@" >"$f.txt" 2>"$f.log"
tail -1 "$f.log"
grep window "$f.txt"
