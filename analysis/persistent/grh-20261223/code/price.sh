#!/bin/bash
# Here after generating 32 blocks: bash code/price.sh 32 0 3 3 22
set -euo pipefail
export TMPDIR="$PWD/.work"
name=".work/fee${1:?blocks}_${2:?first}_${3:?end}"
g++ -std=c++17 -Wall -Wextra -fopenmp -O3 -DBRIDGE_PRICE code/windows.cpp -o "$name"
timeout 10440 "$name" "$@" > "$name.csv" 2> "$name.time"
tail -n2 "$name.time"
