#!/bin/bash
# Here: bash code/no3old.sh 32768 (after past.sh)
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 900000
name=".work/no3old_$1"
g++ -std=c++17 -O3 -Wall -Wextra code/pastfixed.cpp -o "$name"
awk -F, '($3%3)!=0 && ($4%3)!=0' .work/pastlabels.csv | timeout 1800 "$name" "$1" >"$name.csv" 2>"$name.log"
tail -1 "$name.csv"
tail -1 "$name.log"
