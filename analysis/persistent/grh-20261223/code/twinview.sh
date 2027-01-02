#!/bin/bash
# Here: bash code/twinview.sh 512
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 400000
b=$1
out=.work/twinview$b
files=()
: >"$out.sha256"
for ((i=0;i<b;));do
   j=$((2*i))
   if ((i==0));then j=16;fi
   ((j<=b))
   f="code/receipts/crosssum_${i}_$j.sha256"
   awk '$2~/\.x$/' "$f" >>"$out.sha256"
   i=$j
done
sha256sum --quiet -c "$out.sha256"
mapfile -t files < <(awk '{print $2}' "$out.sha256")
g++ -O3 -Wall -Wextra -std=c++17 code/twinview.cpp -lzstd -o "$out"
timeout 1800 python3 -I -B -S code/twinview.py table >"$out.tbl"
sha256sum "$out.tbl" >>"$out.sha256"
timeout 3600 "$out" "$out.tbl" 0 "$b" "${files[@]}" >"$out.raw"
timeout 1200 python3 -I -B -S code/twinview.py "$b" >"$out.txt"
tail -n4 "$out.txt"
