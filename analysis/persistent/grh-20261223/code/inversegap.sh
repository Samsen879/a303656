#!/bin/bash
# Here: bash code/inversegap.sh 40 101
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 360000
name=".work/inversegap_$1_$2"
g++ -std=c++17 -O3 -Wall -Wextra code/inversegap.cpp -o "$name"
timeout 8800 "$name" "$1" "$2" >"$name.raw" 2>"$name.log"
tail -n1 "$name.log"
tail -n1 "$name.raw"
timeout 1400 python3 -I -B -S code/inversegap.py check "$1" "$2" >"$name.txt"
tail -n3 "$name.txt"
