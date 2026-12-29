#!/bin/bash
# From here: bash code/low.sh 256 272 0 4
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
cut=16
if (($1>=1024));then cut=11;else (($2<=1024));fi
extra=()
if (($1>=2048));then cut=8;extra=(-DBRIDGE_43);else (($2<=2048));fi
if (($1>=4096));then cut=8;extra=(-DBRIDGE_44);else (($2<=4096));fi
if (($1>=4608));then cut=5;else (($2<=4608));fi
(($2<=8192))
name=".work/low$1_$2_$3_$4"
g++ -std=c++17 -Wall -Wextra -O3 -fopenmp -DBRIDGE_FRAMES -DBRIDGE_LOW="$cut" "${extra[@]}" code/low.cpp -lzstd -o "$name"
timeout 10080 "$name" "$@" >"$name.csv" 2>"$name.log"
tail -1 "$name.log"
