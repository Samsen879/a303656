#!/bin/bash
# Here after firstexpose.sh: bash code/rescurve.sh 105 105 4 43 2 97 40 97 4
set -euo pipefail
[[ $# == 9 ]]
ulimit -v 1400000
export TMPDIR="$PWD/.work"
base=$1_$2_$3_$4_$5_$6_$7
src=.work/firstexpose_$base
tag=rescurve_${base}_$8_$9
file=.work/$tag
sha256sum --quiet -c "$src.sha256"
g++ -O3 -Wall -Wextra -std=c++17 -march=native code/rescurve.cpp -lgmpxx -lgmp -o "$file"
timeout 8400 "$file" "$1" "$3" "$4" "$5" "$6" "$7" "$8" "$9" "$src.bin.units" "$file.bin" >"$file.csv" 2>"$file.log"
sha256sum "$file.bin" >"$file.sha256"
tail -n4 "$file.csv"
tail -n1 "$file.log"
for s in csv sha256; do if test -f "code/receipts/$tag.$s"; then cmp "$file.$s" "code/receipts/$tag.$s";fi;done
