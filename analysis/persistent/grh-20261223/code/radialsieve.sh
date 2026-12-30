#!/bin/bash
# Here: bash code/radialsieve.sh 1 (indices 1 through 7).
set -euo pipefail
s=$1
case "$s" in 1|2|3|4|5|6|7) ;; *) exit 2;; esac
ulimit -v 850000
mkdir -p .work
export TMPDIR="$PWD/.work"
t=.work/radialsieve_$s
g++ -O3 -march=native -std=c++17 -Wall -Wextra code/radialsieve.cpp -lgmpxx -lgmp -o "$t"
timeout 200 "$t" "$s" 1 >"$t.small"
timeout 8500 "$t" "$s" 0 >"$t.csv"
if test -f "code/receipts/radialsieve_$s.csv"; then cmp "$t.csv" "code/receipts/radialsieve_$s.csv"; fi
