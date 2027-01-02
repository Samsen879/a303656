#!/bin/bash
# Here after firstprice.sh: bash code/firstsplit.sh 105 105 4 43 2 97 40 251
set -euo pipefail
[[ $# == 8 && $7 == 40 ]]
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 1900000
base=firstsieve_$1_$2_$3_$4_$5_$6_$7
key=$1_$2_$3_$4_$5_$6_$7_$8
name=.work/firstsplit_$key
sha256sum --quiet -c ".work/$base.sha256"
g++ -O3 -DFIRST_SPLIT -march=native -Wall -Wextra -std=c++17 code/firstprice.cpp -lgmpxx -lgmp -o "$name"
python3 -I -B -S code/siftranges.py "$8" "$3" >"$name.ranges"
timeout 8400 "$name" "$1" "$3" "$5" "$6" "$4" "$7" "$8" ".work/$base.bin" <"$name.ranges" >"$name.out" 2>"$name.log"
grep -v '^split,' "$name.out" | cmp - "code/receipts/firstprice_$key.csv"
grep '^split,' "$name.out" > "$name.csv"
tail -n1 "$name.log"
if test -f "code/receipts/firstsplit_$key.csv"; then cmp "$name.csv" "code/receipts/firstsplit_$key.csv";fi
python3 -I -B -S code/firstsplit.py "$key"
