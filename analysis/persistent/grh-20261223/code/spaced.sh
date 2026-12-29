#!/bin/bash
# Here: bash code/spaced.sh 4096 4100 sample
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
lo=$1
hi=$2
mode=$3
((4096<=lo && lo<hi && hi<=8192 && hi-lo<=32))
cut=8
if ((lo>=4608));then cut=5; else ((hi<=4608)); fi
if [[ "$mode" == census-sample || "$mode" == census ]];then
   collect=(-DCOLLECT_CRITICAL)
   if [[ "$mode" == census-sample ]];then mode=sample;else mode=run;fi
else
   collect=()
fi
if [[ "$mode" == sample ]]; then
   extra=(-DSHORT_INTERVAL_TEST)
   name=".work/spaced${lo}_${hi}"
   cut=2
elif [[ "$mode" == run ]]; then
   extra=(-DBRIDGE_FOLD="$cut")
   name=".work/fold${lo}_${hi}"
else
   exit 2
fi
g++ -std=c++17 -O3 -Wall -Wextra -fopenmp -DBRIDGE_FRAMES -DBRIDGE_LADDER -DBRIDGE_OFFSET -DBRIDGE_44 -DBRIDGE_SPACING "${collect[@]}" "${extra[@]}" code/memory.cpp -lzstd -o "$name"
timeout 10080 "$name" "$lo" "$hi" "$cut" 1 "$name.edge" >"$name.csv" 2>"$name.log"
if [[ "$mode" == run ]];then
   for ((k=lo;k<hi;k++));do sha256sum ".work/lo$k.pack";done >"$name.sha256"
fi
if ((${#collect[@]}));then sha256sum "$name.edge.bin" >"$name.census";fi
tail -n1 "$name.log"
tail -n1 "$name.csv"
