#!/bin/bash
# Here: bash code/censusmerge.sh 128 256
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 1200000
a=$1
b=$2
mode=${3-run}
((a>=128 && b>a && b<=8192))
j=38
while (( (1<<(j-30)) <= a ));do ((j+=1));done
(( b<=(1<<(j-30)) ))
out=".work/view_${a}_${b}_$mode"
files=()
: >"$out.sha256"
for ((i=a;i<b;));do
  k=$((i+64))
  if [[ "$mode" == sample ]];then
    k=$b
    f=".work/census_${i}_${k}_sample"
    if ((i>=4096));then f=".work/spaced${i}_${k}";fi
  elif ((i<256));then
    f=".work/censusold_${i}_${k}"
  elif ((i<3072));then
    f=".work/repeat_${i}_${k}_run"
  elif ((i<4096));then
    f=".work/rowsrun_${i}_${k}_run"
  else
    matches=(.work/fold${i}_*.census)
    (("${#matches[@]}"==1))
    f="${matches[0]%.census}"
    k="${f##*_}"
  fi
  ((k>i&&k<=b))
  test "$(wc -l < "$f.census")" = 1
  cat "$f.census" >>"$out.sha256"
  files+=("$(awk '{print $2}' "$f.census")")
  i=$k
done
sha256sum --quiet -c "$out.sha256"
g++ -std=c++17 -O3 -Wall -Wextra code/censusmerge.cpp -lzstd -o "$out"
timeout 2100 "$out" "$j" "$mode" "$out" "${files[@]}" >"$out.var" 2>"$out.log"
tail -n1 "$out.log"
tail -n5 "$out.stat"
