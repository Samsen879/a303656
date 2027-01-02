#!/bin/bash
# Here: bash code/shortreal.sh 0 4
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 600000
name=".work/shortreal_$1_$2"
g++ -std=c++17 -DBRIDGE_FRAMES -O3 -Wall -Wextra code/shortreal.cpp -lzstd -o "$name"
python3 -I -B -S code/shortreal.py | timeout 9100 "$name" "$@" >"$name.csv" 2>"$name.log"
tail -n1 "$name.log"
