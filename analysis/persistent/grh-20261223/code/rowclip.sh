#!/bin/bash
# Here: bash code/rowclip.sh 0 32
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 1100000
f=.work/rowclip_$1_$2
g++ -O3 -std=c++17 -Wall -Wextra -DBRIDGE_FRAMES -DROWCLIP code/splitvariance.cpp -lzstd -o "$f"
timeout 8000 "$f" "$@" "$f.txt" >"$f.old" 2>"$f.log"
cmp "$f.old" "code/receipts/splitvariance_$1_$2.txt"
tail -n1 "$f.log"
tail -n2 "$f.txt"
