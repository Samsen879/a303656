#!/bin/bash
# Here: bash code/radialpush.sh 2 (also 1 and 3).
set -euo pipefail
s=$1
case "$s" in 1|2|3) ;; *) exit 2;; esac
ulimit -v 850000
mkdir -p .work
export TMPDIR="$PWD/.work"
t=.work/radialpush_$s
g++ -O3 -march=native -std=c++17 -Wall -Wextra code/radialpush.cpp -lgmpxx -lgmp -o "$t"
for a in 1 0;do
   timeout 200 "$t" "$s" 1 "$a" >"$t.$a.small"
   timeout 8000 "$t" "$s" 0 "$a" >"$t.$a.csv"
   if test -f "code/receipts/radialpush_$s.$a.csv"; then cmp "$t.$a.csv" "code/receipts/radialpush_$s.$a.csv"; fi
done
