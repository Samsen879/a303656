#!/bin/bash
# Here: bash code/lasttop.sh 4064 4096 34
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 2621440
p=".work/lasttop_$1_$2_$3"
g++ -O3 -std=c++17 -DBRIDGE_43 -Wall -Wextra -fopenmp code/lasttop.cpp -o "$p"
timeout 9150 "$p" "$@" >"$p.csv" 2>"$p.log"
tail -n3 "$p.log"
cat "$p.csv"
