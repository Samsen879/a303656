#!/bin/bash
# From here: bash code/pairedsift.sh 15015 251 8 2
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 1820000
name=".work/pairedsift_$1_$2_$3_$4"
g++ -std=c++17 -Wall -Wextra -O3 code/pairedsift.cpp -lgmpxx -lgmp -o "$name"
python3 -I -B -S code/siftranges.py "$2" "$3" > "$name.txt"
timeout 9800 "$name" "$@" < "$name.txt" > "$name.csv" 2>"$name.log"
tail -2 "$name.log"
