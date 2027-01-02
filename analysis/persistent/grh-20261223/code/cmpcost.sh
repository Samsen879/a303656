#!/bin/bash
# Here: bash code/cmpcost.sh 1
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 2400000
if (( $# == 1 ));then set -- "$@" 0 1;fi
n=".work/cmpcost_$1_$2_$3"
g++ -Wall -Wextra -O3 -march=native -fopenmp -std=c++17 code/cmpcost.cpp -lzstd -o "$n"
timeout 8800 "$n" "$@" >"$n.raw" 2>"$n.log"
tail -n1 "$n.log"
tail -n1 "$n.raw"
