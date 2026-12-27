#!/bin/bash
# Here: bash code/close.sh 15015 251 16 2
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 1820000
name=".work/close_$1_$2_$3_$4"
g++ -DCLOSE_STEPS -std=c++17 -Wall -Wextra -O3 code/pairedsift.cpp -lgmpxx -lgmp -o "$name"
python3 -I -B -S code/siftranges.py "$2" "$3" > "$name.txt"
timeout 9600 "$name" "$@" < "$name.txt" > "$name.csv" 2>"$name.log"
tail -2 "$name.log"
