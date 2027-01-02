#!/bin/bash
# Here: bash code/firstsieve.sh 105 105 4 43 2 97 40
set -euo pipefail
[[ $# == 7 ]]
export TMPDIR="$PWD/.work"
mkdir -p .work
ulimit -v 1800000
tag=firstsieve_$1_$2_$3_$4_$5_$6_$7
file=.work/$tag
g++ -std=c++17 -O3 -Wall -Wextra -march=native code/firstsieve.cpp -lgmpxx -lgmp -o "$file"
timeout 8600 "$file" "$@" "$file.bin" > "$file.csv" 2>"$file.log"
sha256sum "$file.bin" >"$file.sha256"
tail -n2 "$file.csv"
tail -n1 "$file.log"
for s in csv sha256; do
   if test -f "code/receipts/$tag.$s";then cmp "$file.$s" "code/receipts/$tag.$s";fi
done
