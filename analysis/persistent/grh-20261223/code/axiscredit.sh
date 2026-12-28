#!/bin/bash
# Here: bash code/axiscredit.sh 0 4
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 650000
name=".work/axiscredit_$1_$2"
g++ -std=c++17 -DBRIDGE_FRAMES -O3 -Wall -Wextra code/axiscredit.cpp -lzstd -o "$name"
python3 -I -B -S code/axiscutoff.py | timeout 9300 "$name" "$@" >"$name.csv" 2>"$name.log"
tail -n1 "$name.log"
