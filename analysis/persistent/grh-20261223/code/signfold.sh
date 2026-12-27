#!/bin/bash
# From here, after the same preconditions as fused.sh: bash code/signfold.sh 512 2 3
set -euo pipefail
export TMPDIR="$PWD/.work"
cut=16
(( $1<=1024 && $2>=2 ))
name=".work/sign0_$1_$2_$3"
g++ -std=c++17 -Wall -Wextra -O3 -fopenmp -DBRIDGE_FRAMES -DBRIDGE_POLAR -DBRIDGE_SIGN -DBRIDGE_LOW="$cut" -DBRIDGE_FUSED code/low.cpp -lzstd -o "$name"
timeout 9700 "$name" 0 "$@" >"$name.csv" 2>"$name.log"
tail -1 "$name.log"
