#!/bin/bash
# From here: bash code/low43.sh 2048 2064 0 4
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
cut=16
extra=()
if (($1>=4608));then cut=5; extra=(-DBRIDGE_44); (($2<=8192))
elif (($1>=4096));then cut=8; extra=(-DBRIDGE_44); (($2<=4608))
elif (($1>=2048));then cut=8; extra=(-DBRIDGE_43); (($2<=4096))
elif (($1>=1024));then cut=11; (($2<=2048))
else (($2<=1024));fi
name=".work/low$1_$2_$3_$4"
g++ -std=c++17 -Wall -Wextra -O3 -fopenmp -DBRIDGE_FRAMES -DBRIDGE_LOW="$cut" "${extra[@]}" code/low.cpp -lzstd -o "$name"
timeout 10080 "$name" "$@" >"$name.csv" 2>"$name.log"
tail -1 "$name.log"
