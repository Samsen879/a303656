#!/bin/bash
# From here: bash code/selplus.sh 512 3 13
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
cut=16
if (($1>1024));then cut=11;fi
extra=()
if (($1>2048));then cut=8;extra=(-DBRIDGE_43);fi
if (($1>4096));then cut=8;extra=(-DBRIDGE_44);fi
if (($1>4608));then cut=5;fi
(($1<=8192))
p=".work/selplus_$1_$2_$3"
g++ -std=c++17 -DBRIDGE_FRAMES -DBRIDGE_LOW="$cut" -DBRIDGE_FUSED -O3 -Wall -Wextra "${extra[@]}" code/selplus.cpp -lzstd -o "$p.rows"
timeout 300 "$p.rows" "$1" > "$p.rows.csv"
g++ -std=c++17 -Wall -Wextra -O3 code/selector.cpp -o "$p"
timeout 9320 "$p" "$2" "$3" <"$p.rows.csv" >"$p.csv"
wc -l "$p.csv"
