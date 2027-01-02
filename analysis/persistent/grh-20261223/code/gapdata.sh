#!/bin/bash
# Here: bash code/gapdata.sh 0 32
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 500000
flags=()
if [[ "$1" == old ]];then
  shift; flags=(-DOLD_ONLY);k=gapdata
else
  k=gaphigh
fi
name=".work/${k}_$1_$2"
g++ -std=c++17 "${flags[@]}" -DBRIDGE_FRAMES -O3 -Wall -Wextra code/gapdata.cpp -lzstd -o "$name"
python3 -I -B -S code/gapdata.py levels >"$name.in"
timeout 8400 "$name" "$@" <"$name.in" >"$name.csv" 2>"$name.log"
tail -n1 "$name.log"
wc -lc "$name.csv"
