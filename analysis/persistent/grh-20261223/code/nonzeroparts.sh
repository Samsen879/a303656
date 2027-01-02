#!/bin/bash
# Here: bash code/nonzeroparts.sh
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 4700000
name=.work/nonzeroparts
g++ -O3 -std=c++17 -DBYSLICE -Wall -Wextra code/firstmean.cpp -lgmpxx -lgmp -o "$name"_mean
timeout 2200 "$name"_mean 255255 12 30000000 16 >"$name"_mean.csv 2>"$name"_mean.log
head -n10 "$name"_mean.csv | cmp - code/receipts/firstmean_255255_12_30000000_16.csv
tail -n1 "$name"_mean.log
g++ -O3 -std=c++17 -DBYSLICE -Wall -Wextra code/nonzerovar.cpp -lgmpxx -lgmp -o "$name"_var
python3 -I -B -S code/siftranges.py 251 12 parts >"$name"_var.txt
timeout 2200 "$name"_var 15015 251 12 <"$name"_var.txt >"$name"_var.csv 2>"$name"_var.log
tail -n1 "$name"_var.log
