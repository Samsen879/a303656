#!/bin/bash
# Here: bash code/repeated.sh 50 9
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 524288
n=.work/repeated_$1_$2
g++ -std=c++17 -Wall -Wextra -O3 code/repeated.cpp -o "$n"
timeout 7200 "$n" "$1" "$2" > "$n.csv" 2>"$n.log"
tail -n 2 "$n.log"
sha256sum "$n.csv"
