#!/bin/bash
# From here: bash code/fold.sh 256 272
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
lo=$1
hi=$2
((lo>=256&&hi<=2048&&hi>lo&&hi-lo<=32))
name=".work/fold${lo}_${hi}"
g++ -std=c++17 -O3 -Wall -Wextra -fopenmp -DBRIDGE_FRAMES -DBRIDGE_FOLD=16 code/memory.cpp -lzstd -o "$name"
timeout 10080 "$name" "$lo" "$hi" 16 1 >"$name.csv" 2>"$name.log"
for ((i=lo;i<hi;i++));do
    sha256sum ".work/lo$i.pack"
done >"$name.sha256"
tail -1 "$name.log"
