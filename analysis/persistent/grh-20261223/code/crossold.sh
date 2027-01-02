#!/bin/bash
# Here: bash code/crossold.sh 0 1
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 900000
name=.work/crossold_$1_$2
g++ -std=c++17 -O3 -Wall -Wextra code/crossold.cpp -lzstd -o "$name"
timeout 3600 "$name" "$1" "$2" "$name.x" >"$name.txt" 2>"$name.log"
sha256sum "$name.x" >"$name.cross"
tail -n1 "$name.log"
cat "$name.txt" "$name.cross"
