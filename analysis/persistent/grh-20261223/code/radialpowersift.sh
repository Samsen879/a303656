#!/bin/bash
# Here after radialextra.sh: bash code/radialpowersift.sh 2 (also 1 and 3).
set -euo pipefail
s=$1
case "$s" in 1|2|3) ;; *) exit 2;; esac
ulimit -v 1200000
mkdir -p .work
export TMPDIR="$PWD/.work"
p=.work/radialpowersift_$s
q=.work/radialextra_$s
sha256sum --quiet -c "$q.sha256"
g++ -O3 -march=native -std=c++17 -Wall -Wextra -DEXPANDED_FILTER -DPOWERSIFT code/radialcount.cpp -lgmpxx -lgmp -o "$p"
python3 -I -B -S code/siftranges.py 137 4 > "$p.test.ranges"
timeout 650 "$p" "$s" 1 "$q.test.bin" < "$p.test.ranges" > "$p.test" 2>"$p.test.log"
python3 -I -B -S code/siftranges.py 251 8 > "$p.ranges"
timeout 9000 "$p" "$s" 0 "$q.bin" < "$p.ranges" > "$p.csv" 2>"$p.log"
tail -1 "$p.log"
if test -f "code/receipts/radialpowersift_$s.csv";then cmp "$p.csv" "code/receipts/radialpowersift_$s.csv";fi
