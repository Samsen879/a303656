#!/bin/bash
# Replay from here: bash code/joinscan.sh 2048
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 1540000
name=".work/joinscan_$1"
g++ -std=c++17 -O3 -Wall -Wextra code/joinscan.cpp -lzstd -o "$name"
time timeout 8400 "$name" "$1" >"$name.csv" 2>"$name.log" || { tail -n3 "$name.log";exit 1; }
tail -n2 "$name.log"
wc -c "$name.csv"
