#!/bin/bash
# From here, after selplus: bash code/topsel.sh 1024 3 13
set -euo pipefail
export TMPDIR="$PWD/.work"
p=".work/topsel_$1_$2_$3"
in=".work/selplus_$1_3_13.rows.csv"
if (($1==256));then in="code/receipts/sel.csv";fi
g++ -std=c++17 -Wall -Wextra -DREDUCE_ZERO_TOP -O3 code/selector.cpp -o "$p"
time timeout 9000 "$p" "$2" "$3" <"$in" >"$p.csv"
wc -l "$p.csv"
