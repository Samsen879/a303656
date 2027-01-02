#!/bin/bash
# Here: bash code/splitnorm.sh 15015 251 16
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 1920000
name=".work/splitnorm_$1_$2_$3"
g++ -std=c++17 -O3 -Wall -Wextra code/splitnorm.cpp -lgmpxx -lgmp -o "$name"
python3 -I -B -S code/siftranges.py "$2" "$3" parts > "$name.txt"
timeout 4800 "$name" "$@" <"$name.txt" >"$name.csv" 2>"$name.log"
tail -2 "$name.log"
sha256sum "$name.csv"
