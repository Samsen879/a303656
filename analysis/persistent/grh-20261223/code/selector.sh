#!/bin/bash
# Here after bash code/selector_rows.sh: bash code/selector.sh 3 13
set -euo pipefail
export TMPDIR="$PWD/.work"
p=".work/sel_$1_$2"
g++ -std=c++17 -Wall -Wextra -O3 code/selector.cpp -o "$p"
time timeout 6100 "$p" "$@" < .work/sel.csv > "$p.csv"
