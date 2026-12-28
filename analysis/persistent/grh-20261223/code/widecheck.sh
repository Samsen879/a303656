#!/bin/bash
# Here: bash code/widecheck.sh 1024 5
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 6700000
name=".work/rawsample_$1_$2"
g++ -O3 -fopenmp -Wall -Wextra -std=c++17 -DWIDE_SMALL code/widesweep.cpp -lzstd -o "$name"
for ((s=0;s<$2;s++));do
  timeout 9000 "$name" "$1" "$s" 0 1 17 >"$name.$s.out" 2>"$name.$s.log"
  python3 -I -B -S code/widecheck.py "$name.$s.out"
done
