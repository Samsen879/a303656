#!/bin/bash
# From here: bash code/fused.sh 512 2 3
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
cut=16
if (($1>1024));then cut=11; (( $3<=2 ));fi
extra=()
if (($1>2048));then cut=8;extra=(-DBRIDGE_43);fi
if (($1>4096));then cut=8;extra=(-DBRIDGE_44);fi
if (($1>4608));then cut=5;fi
(($1<=8192))
name=".work/fused0_$1_$2_$3"
g++ -std=c++17 -Wall -Wextra -O3 -fopenmp -DBRIDGE_FRAMES -DBRIDGE_LOW="$cut" -DBRIDGE_FUSED "${extra[@]}" code/low.cpp -lzstd -o "$name"
timeout 10080 "$name" 0 "$@" >"$name.csv" 2>"$name.log"
tail -1 "$name.log"
