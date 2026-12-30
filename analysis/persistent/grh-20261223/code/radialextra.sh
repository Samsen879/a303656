#!/bin/bash
# In this directory: bash code/radialextra.sh 2 (also 1, 3 and 4).
set -euo pipefail
s=$1
case "$s" in 1|2|3|4) ;; *)exit 2 ;; esac
export TMPDIR="$PWD/.work"
mkdir -p .work
p=.work/radialextra_$s
ulimit -v 1200000
g++ -O3 -march=native -std=c++17 -Wall -Wextra code/radialextra.cpp -o "$p"
timeout 120 "$p" "$s" 1 "$p.test.bin" > "$p.test" 2>"$p.test.log"
timeout 9600 "$p" "$s" 0 "$p.bin" > "$p.csv" 2>"$p.log"
sha256sum "$p.bin" > "$p.sha256"
tail -n1 "$p.log"
if test -f "code/receipts/radialextra_$s.csv";then
    cmp "code/receipts/radialextra_$s.csv" "$p.csv"
    cmp "code/receipts/radialextra_$s.sha256" "$p.sha256"
fi
