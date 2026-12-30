#!/bin/bash
# Here: bash code/pairsuffix.sh 20 15015
set -euo pipefail
ulimit -v 450000
export TMPDIR="$PWD/.work"
f=.work/pairsuffix_$1_$2
g++ -std=c++17 -O3 -Wall -Wextra -march=native code/pairsuffix.cpp -o "$f"
timeout 8100 "$f" "$@" >"$f.txt" 2>"$f.log"
tail -n1 "$f.log"
sha256sum "$f.txt"
