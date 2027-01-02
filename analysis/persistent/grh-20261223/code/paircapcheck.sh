#!/bin/bash
# Here: bash code/paircapcheck.sh 4
set -euo pipefail
ulimit -v 500000
export TMPDIR="$PWD/.work"
f=.work/paircapcheck_$1
g++ -std=c++17 -Wall -Wextra -O3 -march=native code/paircapcheck.cpp -o "$f"
timeout 8600 "$f" "$1" <"code/receipts/paircap_40_$1_20_5_9_14_4_4.csv" >"$f.csv" 2>"$f.log"
tail -n1 "$f.log"
if test -f "code/receipts/${f##*/}.csv";then cmp "$f.csv" "code/receipts/${f##*/}.csv";fi
