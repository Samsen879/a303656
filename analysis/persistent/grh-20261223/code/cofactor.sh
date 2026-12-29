#!/bin/bash
# Here: bash code/cofactor.sh 20 128
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 512000
name=".work/cofactor_$1_$2"
g++ -std=c++17 -Wall -Wextra -O3 code/cofactor.cpp -lgmpxx -lgmp -o "$name"
timeout 3900 "$name" "$@" >"$name.txt" 2>"$name.log"
sed '$d' "$name.log" >"$name.columns"
tail -n1 "$name.log"
