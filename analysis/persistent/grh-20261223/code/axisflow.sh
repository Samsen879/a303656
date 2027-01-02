#!/bin/bash
# Replay here: bash code/axisflow.sh 0 32
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 1000000
name=".work/axisflow_$1_$2"
g++ -std=c++17 -DBRIDGE_FRAMES -O3 -Wall -Wextra code/axisflow.cpp -lzstd -lgmpxx -lgmp -lz -o "$name"
timeout 9000 "$name" "$@" "$name.gz" >"$name.csv" 2>"$name.log"
sha256sum "$name.gz" | tee "$name.sha256"
wc -c "$name.gz"
tail -n2 "$name.csv"
tail -n1 "$name.log"
