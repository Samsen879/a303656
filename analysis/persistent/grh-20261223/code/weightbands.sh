#!/bin/bash
# Here: bash code/weightbands.sh 4096 1
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
name=".work/weightbands_$1_$2"
if (( $# == 2 ));then set -- "$@" 0 1;fi
if (( $4 > 1 ));then name+="_$3_$4";fi
g++ -std=c++17 -O3 -Wall -Wextra -fopenmp -march=native code/weightbands.cpp -lzstd -o "$name"
timeout 9400 "$name" "$@" "$name.over" >"$name.csv" 2>"$name.log"
tail -n1 "$name.log"
head -n2 "$name.csv"
