#!/bin/bash
# From here: bash code/orient.sh 256 2 3 127
set -euo pipefail
export TMPDIR="$PWD/.work"
name=".work/ori$1_$2_$3_$4"
g++ -O3 -Wall -Wextra -DBRIDGE_FRAMES -std=c++17 code/orient.cpp -lzstd -o "$name"
timeout 9900 "$name" "$@" >"$name.csv" 2>"$name.log"
tail -n2 "$name.log"
