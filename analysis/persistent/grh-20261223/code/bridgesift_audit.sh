#!/bin/bash
# From here: TMPDIR="$PWD/.work" bash code/bridgesift_audit.sh
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 550000
ulimit -c 0
name=.work/bridgesift_audit
g++ -std=c++17 -Wall -Wextra -O3 code/bridgesift.cpp -lgmpxx -lgmp -o "$name"
g++ -std=c++17 -Wall -Wextra -O3 code/bridgesift_probe.cpp -lgmpxx -lgmp -o "$name.probe"
"$name" 40 251 12 0 -11 11 143 > "$name.csv"
"$name.probe" > "$name.hi"
python3 -I -B -S code/bridgesift_audit.py "$name.csv" "$name.hi"
