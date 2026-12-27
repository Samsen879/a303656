#!/bin/bash
# From here: bash code/rest.sh
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 850000
g++ -O3 -march=native -std=c++17 -Wall -Wextra code/rest.cpp -o .work/rest
timeout 2700 .work/rest >.work/rest.txt 2>.work/rest.log
tail -2 .work/rest.log
sha256sum .work/rest.txt
