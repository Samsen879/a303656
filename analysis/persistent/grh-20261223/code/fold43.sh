#!/bin/bash
# From here: bash code/fold43.sh 2048 2064
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
lo=$1
hi=$2
((lo>=256&&hi<=4608&&hi>lo&&hi-lo<=32))
cut=16
if ((lo>=2048));then cut=8
elif ((lo>=1024));then cut=11; ((hi<=2048))
else ((hi<=1024));fi
extra=()
if ((lo>=1152));then extra=(-DBRIDGE_LADDER -DBRIDGE_OFFSET);fi
if ((lo>=4096));then extra+=(-DBRIDGE_44)
elif ((lo>=2048));then extra+=(-DBRIDGE_43); ((hi<=4096));fi
name=".work/fold${lo}_${hi}"
g++ -std=c++17 -O3 -Wall -Wextra -fopenmp -DBRIDGE_FRAMES -DBRIDGE_FOLD="$cut" "${extra[@]}" code/memory.cpp -lzstd -o "$name"
timeout 10080 "$name" "$lo" "$hi" "$cut" 1 >"$name.csv" 2>"$name.log"
for ((i=lo;i<hi;i++));do
    sha256sum ".work/lo$i.pack"
done >"$name.sha256"
tail -1 "$name.log"
