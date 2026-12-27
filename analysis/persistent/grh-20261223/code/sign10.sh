#!/bin/bash
# From here: bash code/sign10.sh 6
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 800000
name=".work/sign10_$1"
g++ -O3 -Wall -Wextra -std=c++17 code/sign10.cpp -o "$name"
timeout 4800 "$name" "$1" >"$name.txt" 2>"$name.log"
tail -1 "$name.log"
sha256sum "$name.txt"
