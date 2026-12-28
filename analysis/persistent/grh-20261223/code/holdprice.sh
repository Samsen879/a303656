#!/bin/bash
# Here: bash code/holdprice.sh 128 129 sample
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 450000
name=.work/holdprice_$1_$2_$3
g++ -O3 -std=c++17 -Wall -Wextra -march=native -DRECORD_CHARGE code/holdout.cpp -o "$name"
timeout 9600 "$name" "$@" "$name.fees" >"$name.txt" 2>"$name.log"
tail -1 "$name.log"
cat "$name.fees"
