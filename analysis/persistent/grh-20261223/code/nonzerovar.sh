#!/bin/bash
# Here: bash code/nonzerovar.sh 15015 251 12
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 2400000
name=".work/nonzerovar_$1_$2_$3"
if (($#>3));then name="$name"_test;fi
g++ -O3 -std=c++17 -Wall -Wextra code/nonzerovar.cpp -lgmpxx -lgmp -o "$name"
if (($#==3)) || [[ "$4" == deep ]]; then python3 -I -B -S code/siftranges.py "$2" "$3" >"$name.txt"
else : >"$name.txt";fi
timeout 9800 "$name" "$@" <"$name.txt" >"$name.csv" 2>"$name.log"
tail -n2 "$name.log"
tail -n1 "$name.csv"
