#!/bin/bash
# Here: bash code/ordview.sh 128 256
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 1100000
a=$1
b=$2
mode=${3-run}
((a>=128 && b>a && b<=8192))
out=".work/ordview_${a}_${b}_$mode"
files=()
for ((i=a;i<b;));do
  j=38
  while (( (1<<(j-30)) <= i ));do ((j+=1));done
  k=$((1<<(j-30)))
  ((k<=b))||k=$b
  t=".work/view_${i}_${k}_$mode"
  sha256sum --quiet -c "$t.sha256"
  n=$i
  while read -r hash f;do
    row=$(awk -v l="$n" '$1=="part" && $2==l {print $3}' "$t.stat")
    ((row>n&&row<=k))
    files+=("$n" "$row" "$f")
    n=$row
  done <"$t.sha256"
  ((n==k))
  i=$k
done
g++ -O3 -Wall -Wextra -std=c++17 code/ordview.cpp -lzstd -o "$out"
timeout 1200 "$out" "$mode" "$out.support" "${files[@]}" >"$out.raw" 2>"$out.log"
tail -n1 "$out.log"
sha256sum "$out.support" >"$out.sha256"
awk '$2==6' "$out.raw"
