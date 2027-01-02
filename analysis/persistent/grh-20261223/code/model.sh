#!/bin/bash
# Replay here: bash code/model.sh
set -eu
mkdir -p .work
export TMPDIR="$PWD/.work"
g++ -O3 -std=c++17 -Wall -Wextra code/model.cpp -lgmpxx -lgmp -o .work/model
pids=()
for i in 0 4 8; do
  timeout 2400 .work/model 20261226 4 100000 0 8 "$i" > ".work/sim-$i.csv" &
  pids+=("$!")
done
for pid in "${pids[@]}"; do wait "$pid"; done
python3 -I -B -S code/model.py .work/sim-{0,4,8}.csv >.work/model.txt
cmp .work/model.txt code/receipts/model.txt
