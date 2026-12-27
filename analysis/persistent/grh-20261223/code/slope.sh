#!/bin/bash
# From here: bash code/slope.sh 7
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 1000000
name=".work/slope$1"
g++ -DSLOPE -O3 -Wall -Wextra -std=c++17 code/sign10.cpp -o "$name"
timeout 9000 "$name" "$1" >"$name.txt" 2>"$name.log"
tail -1 "$name.log"
sha256sum "$name.txt"
