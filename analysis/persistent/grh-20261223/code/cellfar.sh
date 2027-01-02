#!/bin/bash
# Here: bash code/cellfar.sh 30
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 512000
f=".work/cellfar_$1"
g++ -Wall -Wextra -O3 -std=c++17 code/cellfar.cpp -lgmpxx -lgmp -o "$f"
timeout 3400 "$f" "$1" >"$f.txt" 2>"$f.log"
tail -n1 "$f.log"
