#!/bin/bash
# Here after the four radialextra.sh short tables: bash code/radialmeancheck.sh
set -euo pipefail
ulimit -v 850000
export TMPDIR="$PWD/.work"
g++ -std=c++17 -Wall -Wextra -O3 -DRADIAL_MEAN code/radialcert.cpp -o .work/radialmeancheck
timeout 600 .work/radialmeancheck >.work/radialmeancheck.txt
if test -f code/receipts/radialmeancheck.txt;then cmp .work/radialmeancheck.txt code/receipts/radialmeancheck.txt;fi
g++ -std=c++17 -Wall -Wextra -O3 -DRADIAL_MEAN -DMEAN_TRIAL code/radialsieve.cpp -lgmpxx -lgmp -o .work/radialmeancheck_short
for s in 4 5 6 7;do
    timeout 180 .work/radialmeancheck_short "$s" 1 >".work/radialmean_$s.small" 2>".work/radialmean_$s.small.log"
    grep '^filter' ".work/radialmean_$s.small.log"
done
