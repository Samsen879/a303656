#!/bin/bash
# Here: bash code/divweight.sh 9 1000000   (or 9 1000 test)
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 1950000
name=".work/divweight_$1_$2"
g++ -std=c++17 -O3 -Wall -Wextra -DDIVWEIGHT code/splitnorm.cpp -lgmpxx -lgmp -o "$name"
if (($#==3));then
  timeout 200 "$name" 105 251 4 "$1" "$2" >"$name.test" 2>"$name.log"
else
  timeout 2400 "$name" 15015 251 16 "$1" "$2" <code/receipts/splitnorm_ranges.txt >"$name.csv" 2>"$name.log"
  sha256sum "$name.csv"
fi
head -1 "$name.log"
tail -1 "$name.log"
