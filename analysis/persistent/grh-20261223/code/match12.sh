#!/bin/bash
# Here: bash code/match12.sh 0 (repeat with 1 and 2)
set -euo pipefail
c="$1"
[[ "$c" =~ ^[012]$ ]]
sig="${2:-12}"
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 480000
if ((c==0));then r=0;else r=4;fi
L=()
for l in 226 256;do
  for u in {0..4};do L+=("exact${l}_${u}_$r");done
done
n="$PWD/.work/match${sig}_$c"
timeout 3000 python3 -I -B -S code/matchcap.py 1024 "$sig" 256 -- "${L[@]}" --parity "$c" >"$n.txt"
timeout 3000 python3 -I -B -S code/matchaudit.py "$n" 256 -- "${L[@]}" >"${n}_check.txt"
tail -n2 "${n}_check.txt"
