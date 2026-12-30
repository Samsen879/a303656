#!/bin/bash
# Here after radialextra.sh 1..4: bash code/radialmean.sh 6 (also 4,5,7).
set -euo pipefail
s=$1
case "$s" in 4|5|6|7) ;; *)exit 2;; esac
ulimit -v 850000
mkdir -p .work
export TMPDIR="$PWD/.work"
p=.work/radialmean_$s
for f in .work/radialextra_{1,2,3,4}.sha256;do sha256sum --quiet -c "$f";done
g++ -std=c++17 -Wall -Wextra -O3 -march=native -DRADIAL_MEAN -DMEAN_TRIAL code/radialsieve.cpp -lgmpxx -lgmp -o "$p.short"
timeout 180 "$p.short" "$s" 1 >"$p.small" 2>"$p.small.log"
g++ -std=c++17 -Wall -Wextra -O3 -march=native -DRADIAL_MEAN code/radialsieve.cpp -lgmpxx -lgmp -o "$p"
timeout 8500 "$p" "$s" 0 >"$p.csv" 2>"$p.log"
grep '^filter ' "$p.log"
tail -1 "$p.log"
if test -f "code/receipts/radialmean_$s.csv";then cmp "code/receipts/radialmean_$s.csv" "$p.csv";fi
