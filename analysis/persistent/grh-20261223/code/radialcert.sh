#!/bin/bash
# Here after radialextra.sh 1, 2, 3: bash code/radialcert.sh
set -euo pipefail
ulimit -v 400000
export TMPDIR="$PWD/.work"
g++ -Wall -Wextra -O3 -std=c++17 code/radialcert.cpp -o .work/radialcert
timeout 600 .work/radialcert >.work/radialcert.txt
cat .work/radialcert.txt
if test -f code/receipts/radialcert.txt;then cmp .work/radialcert.txt code/receipts/radialcert.txt;fi
