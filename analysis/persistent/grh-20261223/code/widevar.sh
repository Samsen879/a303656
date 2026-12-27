#!/bin/bash
# Here: bash code/widevar.sh 15015 251 12 1000000
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 2100000
name=".work/widevar_${1}_${2}_${3}_${4}"
(( $4>=97 && $4<=10000000 ))
if (($#==5));then
    (( $1==105 && $2==113 && $3==4 )); name=${name}_test
    g++ -O3 -std=c++17 -DHALF_INDEX -DWIDE_HALF -DSIGNVAR="$4" -Wall -Wextra code/nonzerovar.cpp -lgmpxx -lgmp -o "$name"
    python3 -I -B -S code/siftranges.py "$2" "$3" >"$name.txt"
    timeout 600 "$name" "$1" "$2" "$3" deep <"$name.txt" 2>"$name.log" | gzip -n >"$name.csv.gz"
else
    g++ -O3 -std=c++17 -DBYSLICE -DHALF_INDEX -DWIDE_HALF -DSIGNVAR="$4" -Wall -Wextra code/nonzerovar.cpp -lgmpxx -lgmp -o "$name"
    python3 -I -B -S code/siftranges.py "$2" "$3" parts >"$name.txt"
    timeout 2700 "$name" "$1" "$2" "$3" <"$name.txt" >"$name.csv" 2>"$name.log"
fi
grep '^rebate' "$name.log"
tail -1 "$name.log"
