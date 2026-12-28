#!/bin/bash
# Here: bash code/ordmoment.sh 0 32
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 650000
name=".work/ordmoment_$1_$2"
g++ -std=c++17 -DBRIDGE_FRAMES -O3 -Wall -Wextra code/ordmoment.cpp -lzstd -o "$name"
python3 -I -B -S -c 'for j in range(23,39):
    x=int(2**(j/3)+1e-7)
    assert x**3<=2**j<(x+1)**3
    print(j,x)' | timeout 9400 "$name" "$@" >"$name.csv" 2>"$name.log"
tail -n1 "$name.log"
wc -lc "$name.csv"
