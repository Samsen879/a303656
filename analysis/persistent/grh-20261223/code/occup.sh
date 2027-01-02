#!/bin/bash
# Here: bash code/occup.sh 20 64
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 512000
name=".work/occup_$1_$2"
g++ -std=c++17 -Wall -Wextra -O3 code/occup.cpp -lgmpxx -lgmp -o "$name"
timeout 3900 "$name" "$@" >"$name.txt" 2>"$name.log"
tail -n1 "$name.log"
