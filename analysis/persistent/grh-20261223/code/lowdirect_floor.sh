#!/bin/bash
# Replay here: bash code/lowdirect_floor.sh | cmp - code/receipts/lowdirect_floor.txt
set -euo pipefail
ulimit -c 0
ulimit -v 921600
export TMPDIR="$PWD/.work" OMP_NUM_THREADS=1
mkdir -p .work/lowdirect-tmp
TMPDIR="$PWD/.work/lowdirect-tmp" g++ -pipe -std=c++17 -O3 -Wall -Wextra \
   code/lowdirect_floor.cpp -o .work/lowdirect-floor
timeout 900 .work/lowdirect-floor > .work/lowdirect-profile.txt
python3 -I -B -S code/lowdirect_floor.py .work/lowdirect-profile.txt
