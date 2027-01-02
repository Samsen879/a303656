#!/bin/bash
# Replay here: bash code/regen.sh
set -eu
mkdir -p .work
export TMPDIR="$PWD/.work"
src=../n-tail-20261213/code
g++ -std=c++17 -Wall -Wextra -O3 "$src"/raydata.cpp -o .work/raydata
g++ -std=c++17 -Wall -Wextra -O3 "$src"/merge4.cpp -o .work/merge4
timeout 2000 .work/raydata 10000000 2000000000 .work/rays2b.bin &
lo=$!
timeout 2000 .work/raydata 2000000000 4000000000 .work/upper4.bin &
hi=$!
wait "$lo"
wait "$hi"
.work/merge4 .work/rays2b.bin .work/upper4.bin .work/full4.bin
sha256sum .work/{rays2b,upper4,full4}.bin
echo '24ee6d76467420a27c53168a09c5a54a70d980ae530c0403fca61c00198ed1b4  .work/full4.bin' | sha256sum -c -
