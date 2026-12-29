#!/bin/bash
# Here: bash code/crossonly.sh 1536 1600
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 450000
name=.work/crossonly_$1_$2
g++ -O3 -std=c++17 -Wall -Wextra -march=native -DRECORD_CHARGE -DCOLLECT_CROSS code/holdout.cpp -lzstd -o "$name"
timeout 9600 "$name" "$1" "$2" run "$name.fees" >"$name.txt" 2>"$name.log"
cmp "$name.txt" "code/receipts/holdout_$1_$2_run.txt"
cmp "$name.fees" "code/receipts/holdprice_$1_$2_run.fees"
sha256sum "$name.fees.x" >"$name.cross"
tail -n1 "$name.log"
cat "$name.cross"
