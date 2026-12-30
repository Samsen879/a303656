#!/bin/bash
# Replay here: bash code/toptilt.sh 3 19 | cmp - code/receipts/toptilt_3_19.csv
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -c 0
cap=$(ulimit -Sv)
if [[ "$cap" == unlimited || "$cap" -gt 460800 ]]; then ulimit -Sv 460800; fi
mkdir -p .work
p=".work/toptilt_$1_$2"
src=code/receipts/toptilt.rows.csv
echo "db1c52ec22bbe1ad146af1bf43cec75a72767ff8a9ffa4634a36650b9530fbd5  $src" | sha256sum -c - >&2
g++ -O3 -std=c++17 -Wall -Wextra code/toptilt.cpp -o "$p"
timeout 7200 "$p" "$1" "$2" <"$src"
