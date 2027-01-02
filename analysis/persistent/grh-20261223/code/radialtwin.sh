#!/bin/bash
# Here: bash code/radialtwin.sh 1 (also 2 and 3).
set -euo pipefail
s=$1
case "$s" in 1|2|3) ;; *) exit 2;; esac
ulimit -v 850000
mkdir -p .work
export TMPDIR="$PWD/.work"
t=.work/radialtwin_$s
g++ -O3 -march=native -std=c++17 -DRADIAL_TWIN -Wall -Wextra code/radialsieve.cpp -lgmpxx -lgmp -o "$t"
timeout 200 "$t" "$s" 1 >"$t.small"
timeout 8500 "$t" "$s" 0 >"$t.csv"
cut -d, -f1-4 "$t.csv" |cmp - "code/receipts/radialsieve_$s.csv"
if test -f "code/receipts/radialtwin_$s.csv"; then cmp "$t.csv" "code/receipts/radialtwin_$s.csv";fi
