#!/bin/bash
# From here: bash code/radialgrid.sh 2 (also 1 and 3).
set -euo pipefail
s=$1
case "$s" in 1|2|3) ;; *) exit 2;; esac
ulimit -v 1400000
mkdir -p .work
export TMPDIR="$PWD/.work"
p=.work/radialgrid_$s
g++ -O3 -march=native -std=c++17 -Wall -Wextra code/radialgrid.cpp -lgmpxx -lgmp -o "$p"
python3 -I -B -S code/siftranges.py 137 4 > "$p.test.ranges"
timeout 200 "$p" "$s" 1 < "$p.test.ranges" > "$p.test" 2>"$p.test.log"
python3 -I -B -S code/siftranges.py 251 8 > "$p.ranges"
timeout 9000 "$p" "$s" 0 < "$p.ranges" > "$p.csv" 2>"$p.log"
tail -1 "$p.log"
if test -f "code/receipts/radialgrid_$s.csv";then cmp "$p.csv" "code/receipts/radialgrid_$s.csv";fi
