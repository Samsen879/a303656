#!/bin/bash
# Here: bash code/axiscoupon.sh 3072 1 0 1
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
name=".work/axiscoupon_$1_$2_$3_$4"
g++ -std=c++17 -O3 -Wall -Wextra -fopenmp -march=native -DAXIS_COUPON code/rangesquare.cpp -lzstd -o "$name"
timeout 9520 "$name" "$@" "$name.txt" >"$name.csv" 2>"$name.log"
tail -n1 "$name.log"
head -n1 "$name.txt"
