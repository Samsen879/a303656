#!/bin/bash
# Here: bash code/cellbudget.sh 16 16
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 512000
name=".work/cellbudget_$1_$2"
g++ -std=c++17 -O3 -Wall -Wextra code/cellbudget.cpp -lgmpxx -lgmp -o "$name"
timeout 600 "$name" "$@" >"$name.txt" 2>"$name.log"
tail -n1 "$name.log"
