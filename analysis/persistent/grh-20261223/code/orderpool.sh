#!/bin/bash
# Here: bash code/orderpool.sh 0 512
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 2270000
a=$1
b=$2
((a>=0 && b>a && b<=4096))
out=".work/orderpool_${a}_$b"
files=()
: >"$out.sha256"
for ((i=a;i<b;));do
  if ((i<256));then
    j=$((i+32))
    if ((i<32));then j=$((i+16));fi
    f=".work/crossold_${i}_${j}"
  else
    j=$((i+64))
    f=".work/rowsrun_${i}_${j}_run"
    if ((i<3072));then f=".work/repeat_${i}_${j}_run";fi
    if [[ ! -s "$f.cross" ]];then f=".work/crossonly_${i}_${j}";fi
  fi
  ((j<=b))
  test "$(wc -l < "$f.cross")" = 1
  cat "$f.cross" >>"$out.sha256"
  files+=("$(awk '{print $2}' "$f.cross")")
  i=$j
done
sha256sum --quiet -c "$out.sha256"
g++ -std=c++17 -O3 -Wall -Wextra code/orderpool.cpp -lzstd -o "$out"
timeout 3600 "$out" "$out.pairs" "$a" "$b" "${files[@]}" >"$out.stat" 2>"$out.log"
sha256sum "$out.pairs" >>"$out.sha256"
tail -n1 "$out.log"
tail -n3 "$out.stat"
