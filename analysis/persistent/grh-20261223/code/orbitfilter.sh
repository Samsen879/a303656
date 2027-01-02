#!/bin/bash
# Here: bash code/orbitfilter.sh
set -euo pipefail
export TMPDIR="$PWD/.work"
src=.work/selplus_4096_3_13.rows.csv
test "$(sha256sum "$src" | cut -d' ' -f1)" = "$(awk 'NR==1 {print $NF}' code/receipts/selplus_4096.txt)"
g++ -std=c++17 -Wall -Wextra -O3 code/orbitfilter.cpp -o .work/orbitfilter
timeout 800 .work/orbitfilter <"$src" >.work/orbitpairs.txt 2>.work/orbitfilter.log
cat .work/orbitfilter.log
sha256sum .work/orbitpairs.txt
