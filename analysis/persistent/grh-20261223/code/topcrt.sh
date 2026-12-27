#!/bin/bash
# Here: bash code/topcrt.sh 105  (or bash code/topcrt.sh 15015 16)
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 1500000
name=".work/topcrt_$1"
if (($#>1)); then name="$name"_"$2";fi
g++ -std=c++17 -O3 -Wall -Wextra code/topcrt.cpp -lgmpxx -lgmp -o "$name"
python3 -I -B -S -c "import sys;sys.path.insert(0,'code');from cost39 import cuts;print(*cuts[:31])" >"$name.cuts"
timeout 9000 "$name" "$@" <"$name.cuts" >"$name.csv" 2>"$name.log"
tail -2 "$name.log"
sha256sum "$name.csv"
