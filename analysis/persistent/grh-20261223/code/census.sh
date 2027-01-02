#!/bin/bash
# Here: bash code/census.sh 128 129 sample
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 450000
name=.work/rowsrun_$1_$2_$3
mode=$3
if [[ "$mode" == repeat ]];then mode=run;name=.work/repeat_$1_$2_run;fi
if [[ "$mode" == sample ]];then name=.work/census_$1_$2_sample;fi
g++ -O3 -std=c++17 -Wall -Wextra -march=native -DROW_SPLIT -DRECORD_CHARGE -DCOLLECT_CRITICAL -DCOLLECT_CROSS code/holdout.cpp -lzstd -o "$name"
timeout 9600 "$name" "$1" "$2" "$mode" "$name.fees" >"$name.txt" 2>"$name.log"
sha256sum "$name.fees.bin" >"$name.census"
sha256sum "$name.fees.x" >"$name.cross"
tail -n1 "$name.log"
cat "$name.fees.rows" "$name.census"
