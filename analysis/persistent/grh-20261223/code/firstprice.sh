#!/bin/bash
# Here after firstsieve.sh: bash code/firstprice.sh 105 105 4 43 2 97 40 251
set -euo pipefail
[[ $# == 8 ]]
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 1900000
base=firstsieve_$1_$2_$3_$4_$5_$6_$7
tag=firstprice_$1_$2_$3_$4_$5_$6_$7_$8
name=.work/$tag
sha256sum --quiet -c ".work/$base.sha256"
g++ -O3 -march=native -Wall -Wextra -std=c++17 code/firstprice.cpp -lgmpxx -lgmp -o "$name"
python3 -I -B -S code/siftranges.py "$8" "$3" >"$name.ranges"
timeout 8400 "$name" "$1" "$3" "$5" "$6" "$4" "$7" "$8" ".work/$base.bin" <"$name.ranges" >"$name.csv" 2>"$name.log"
tail -n1 "$name.log"
if test -f "code/receipts/$tag.csv"; then cmp "$name.csv" "code/receipts/$tag.csv";fi
