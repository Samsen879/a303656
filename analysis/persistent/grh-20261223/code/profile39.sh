#!/bin/bash
# From here: bash code/profile39.sh 256
set -euo pipefail
export TMPDIR="$PWD/.work"
n=$1
g++ -O3 -Wall -Wextra -std=c++17 -DBRIDGE_FRAMES code/profile.cpp -lzstd -o .work/profile39
timeout 9600 .work/profile39 "$n" > ".work/profile$n.csv"
python3 -I -B -S code/endpoints.py "$n" .work/endpoints39.csv
if [[ -f "code/receipts/profile$n.csv" ]]; then
    cmp ".work/profile$n.csv" "code/receipts/profile$n.csv"
fi
