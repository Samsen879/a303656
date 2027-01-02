#!/bin/bash
# Here: bash code/qmask.sh 4 16 3001 3012
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 420000
f=".work/qmask_$1_$2_$3_$4"
g=".work/qgrant_$1_$2_$3_$4.txt"
if [ "$1" = 1024 ] && [ "$2" = 4608 ]; then
  if [ "$3" -ge 3001 ]; then t=11; else t=8; fi
  cut -d' ' -f1,2 "code/receipts/qmatrix_4608_$t.txt" >"$f.batches"
elif [ "$1" = 4 ] && [ "$2" = 16 ]; then
  printf '%s\n' '4 6' '6 8' '8 10' '10 12' '12 14' '14 16' >"$f.batches"
else
  exit 2
fi
g++ -std=c++17 -O3 -Wall -Wextra -DGRANT_SIEVE code/qgrant.cpp -o "$f"
timeout 9900 "$f" "$@" "$f.txt" <"$f.batches" >"$f.old" 2>"$f.log"
if [ -s "$g" ];then cmp "$f.old" "$g";else mv "$f.old" "$g";fi
head -n2 "$g"
tail -n1 "$g"
head -n1 "$f.txt"
tail -n1 "$f.log"
