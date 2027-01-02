#!/bin/bash
# Here: bash code/compact.sh 8 0 4 2 19
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
name=".work/add${1:?blocks}_${2:?first}_${3:?end}"
g++ -std=c++17 -Wall -Wextra -fopenmp -O3 -DCOMPACT -DAPPEND_WINDOW -DBRIDGE_PRICE -DBRIDGE_FRAMES code/windows.cpp -lzstd -o "$name"
timeout 10200 "$name" "$@" > "$name.csv" 2> "$name.time"
tail -n2 "$name.time"
