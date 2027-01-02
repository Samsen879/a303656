#!/bin/bash
# Here after rescurve.sh: bash code/resprice.sh 105 105 4 43 2 97 40 97 4 251
set -euo pipefail
[[ $# == 10 && ($7 == 12 || $7 == 40) ]]
ulimit -v 1200000
export TMPDIR="$PWD/.work"
key=$1_$2_$3_$4_$5_$6_$7_$8_$9
curve=.work/rescurve_$key
tag=resprice_${key}_${10}
file=.work/$tag
sha256sum --quiet -c "$curve.sha256"
g++ -O3 -march=native -Wall -Wextra -std=c++17 -DGCD_GRID="$7" code/resprice.cpp -lgmpxx -lgmp -o "$file"
python3 -I -B -S code/siftranges.py "${10}" "$3" >"$file.ranges"
timeout 8600 "$file" "$1" "$3" "$5" "$6" "$8" "$9" "${10}" "$curve.bin" <"$file.ranges" >"$file.csv" 2>"$file.log"
tail -n1 "$file.log"
if [[ $7 == 40 && $8 -lt ${10} ]]; then
    grep '^direct,' "$file.log" >"$file.direct"
    if test -f "code/receipts/$tag.direct";then cmp "$file.direct" "code/receipts/$tag.direct";fi
fi
if test -f "code/receipts/$tag.csv";then cmp "$file.csv" "code/receipts/$tag.csv";fi
