#!/bin/bash
# Here: bash code/radialrows.sh 1024 1028 3
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 950000
lo=$1
hi=$2
s=$3
testmode=${4:-0}
max=11
if ((hi>2048));then max=8;fi
if ((hi>4608));then max=5;fi
out=".work/radialrows_${lo}_${hi}_${s}_${testmode}"
g++ -O3 -march=native -std=c++17 -Wall -Wextra -fopenmp -DBRIDGE_FRAMES -DBRIDGE_LOW="$max" -DBRIDGE_FUSED -DBRIDGE_44 code/radialrows.cpp -lzstd -o "$out"
timeout 9200 "$out" "$lo" "$hi" "$s" "$testmode" >"$out.csv" 2>"$out.log"
tail -1 "$out.csv";cat "$out.log"
