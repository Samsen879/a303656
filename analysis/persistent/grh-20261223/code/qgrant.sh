#!/bin/bash
# Here: bash code/qgrant.sh 1024 4096 3001 3517
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 420000
f=".work/qgrant_$1_$2_$3_$4"
g++ -O3 -std=c++17 -Wall -Wextra code/qgrant.cpp -o "$f"
timeout 9900 "$f" "$@" >"$f.txt" 2>"$f.log"
head -n2 "$f.txt"
tail -n1 "$f.txt"
tail -n1 "$f.log"
