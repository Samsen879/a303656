#!/bin/bash
# Here: bash code/sharedpart.sh 15015 251 8
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 1050000
name=".work/sharedpart_$1_$2_$3"
g++ -Wall -Wextra -O3 -std=c++17 code/sharedpart.cpp -lgmpxx -lgmp -o "$name"
timeout 2000 "$name" "$@" >"$name.txt" 2>"$name.log"
tail -1 "$name.log"
