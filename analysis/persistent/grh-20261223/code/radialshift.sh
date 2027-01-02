#!/bin/bash
# Here: bash code/radialshift.sh
set -euo pipefail
ulimit -v 750000
mkdir -p .work
export TMPDIR="$PWD/.work"
g++ -O3 -std=c++17 -Wall -Wextra code/radialshift.cpp -lgmpxx -lgmp -o .work/radialshift
timeout 120 .work/radialshift >.work/radialshift.txt
wc -c .work/radialshift.txt
if test -f code/receipts/radialshift.sha256;then sha256sum --quiet -c code/receipts/radialshift.sha256;fi
