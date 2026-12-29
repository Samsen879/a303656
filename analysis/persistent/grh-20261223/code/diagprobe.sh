#!/bin/bash
# Here: bash code/diagprobe.sh 0 3
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 1048576
name=".work/diagprobe_$1_$2"
g++ -O3 -std=c++17 -Wall -Wextra code/diagprobe.cpp -lgmpxx -lgmp -o "$name"
timeout 6800 "$name" "$@" >"$name.txt" 2>"$name.log"
wc -lc "$name.txt"
tail -n2 "$name.log"
