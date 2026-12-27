#!/bin/bash
# Here: bash code/splitgrid.sh 38
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 1850000
((38<=$1 && $1<=96))
name=".work/splitgrid_$1"
g++ -std=c++17 -O3 -Wall -Wextra -DGCD_GRID="$1" code/splitnorm.cpp -lgmpxx -lgmp -o "$name"
python3 -I -B -S code/siftranges.py 251 16 parts > "$name.txt"
cmp "$name.txt" code/receipts/splitnorm_ranges.txt
timeout 3600 "$name" 15015 251 16 < "$name.txt" > "$name.csv" 2>"$name.log"
tail -2 "$name.log"
wc -c "$name.csv"
sha256sum "$name.csv"
