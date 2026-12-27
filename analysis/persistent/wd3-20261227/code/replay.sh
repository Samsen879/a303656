#!/usr/bin/env bash
# From wd3-20261227: bash code/replay.sh
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p .work
export TMPDIR="$PWD/.work"
CXXFLAGS=(-std=c++17 -O3 -Wall -Wextra)
g++ "${CXXFLAGS[@]}" code/cyclo.cpp -lgmpxx -lgmp -o .work/cyclo
g++ "${CXXFLAGS[@]}" code/inert.cpp -o .work/inert
g++ "${CXXFLAGS[@]}" code/model.cpp -lgmpxx -lgmp -o .work/model
python3 -I -B -S code/check_wd3.py
.work/inert 100000 .work/small.bin
.work/model 100000 .work/small.bin .work/small
python3 -I -B -S code/audit.py .work/small .work/small.bin
timeout 4800 .work/cyclo 1 74000 >.work/cyA.csv
timeout 4800 .work/cyclo 74001 100000 >.work/cyB.csv
{ cat .work/cyA.csv; tail -n +2 .work/cyB.csv; } >.work/cyclo.csv
timeout 4800 .work/inert 4000000000 .work/inert.bin
echo "67def72aee2fcf1aacb9522eefbe62cfd8eda5f4ff81d538f10ab37c06f4ddc6  .work/inert.bin" | sha256sum -c -
timeout 4800 .work/model 4000000000 .work/inert.bin .work/model
python3 -I -B -S code/audit.py .work/model .work/inert.bin .work/cyclo.csv
for name in cyclo model_d model_p model_n model_overlap; do
  cmp ".work/$name.csv" "code/receipts/$name.csv"
done
python3 -I -B -S code/summary.py code/receipts >.work/tables.txt
echo "PASS. Tables are in .work/tables.txt"
