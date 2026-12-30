#!/bin/bash
# Here after CENSUS: bash code/fieldrows.sh 38 | python3 -I -B -S code/fieldrows.py
set -euo pipefail
ulimit -v 1200000
export TMPDIR="$PWD/.work"
j=$1
((j>=38&&j<=42))
a=$((1<<(j-31)))
b=$((2*a))
file="code/receipts/view_${a}_${b}_run.sha256"
sha256sum --quiet -c "$file"
mapfile -t data < <(awk '{print $2}' "$file")
f=".work/fieldrows_$j"
g++ -O3 -Wall -Wextra -std=c++17 code/fieldrows.cpp -lzstd -o "$f"
timeout 3000 "$f" "$j" "${data[@]}"
