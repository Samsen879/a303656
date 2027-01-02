#!/bin/bash
# Here: bash code/qbench.sh 1024 1056 3001 3200
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 420000
f=".work/qbench_$1_$2_$3_$4"
g++ -O3 -std=c++17 -Wall -Wextra code/qbench.cpp -o "$f"
timeout 6900 "$f" "$@" >"$f.txt" 2>"$f.log"
tail -n2 "$f.txt"
tail -n1 "$f.log"
