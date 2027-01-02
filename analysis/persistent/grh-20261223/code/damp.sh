#!/bin/bash
# Here: bash code/damp.sh 262144 5 200
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 524288
name=".work/damp_$1_$2_$3"
g++ -O3 -std=c++17 -Wall -Wextra code/damp.cpp -lgmpxx -lgmp -o "$name"
timeout 7300 "$name" "$@" > "$name.csv" 2> "$name.log"
tail -1 "$name.log"
