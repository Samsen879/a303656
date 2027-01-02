#!/bin/bash
# Here after firstsieve.sh: bash code/firstexpose.sh 105 105 4 43 2 97 40
set -euo pipefail
[[ $# == 7 ]]
export TMPDIR="$PWD/.work"
mkdir -p .work
ulimit -v 1800000
key=$1_$2_$3_$4_$5_$6_$7
file=.work/firstexpose_$key
g++ -std=c++17 -O3 -Wall -Wextra -march=native -DFIRST_EXPOSE code/firstsieve.cpp -lgmpxx -lgmp -o "$file"
timeout 8600 "$file" "$@" "$file.bin" > "$file.csv" 2>"$file.log"
sha256sum "$file.bin.units" >"$file.sha256"
cmp "$file.csv" "code/receipts/firstsieve_$key.csv"
cmp "$file.bin" ".work/firstsieve_$key.bin"
tail -n1 "$file.log"
if test -f "code/receipts/firstexpose_$key.sha256"; then cmp "$file.sha256" "code/receipts/firstexpose_$key.sha256";fi
