#!/usr/bin/env bash
# From wd3-20261227: bash code/quick.sh
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p .work
export TMPDIR="$PWD/.work"
py=(python3 -I -B -S)
for script in ../../wave4/tools/test_fibrekit.py ../wall-20261223/code/{paired,witness_sparsity}.py \
              code/{check_wd3,window,reduction,capacity,directions,mss,sieve,budgets,collisions}.py; do
    echo "== $script =="
    "${py[@]}" "$script"
done
sha256sum -c code/receipts/sha256.txt
"${py[@]}" code/summary.py code/receipts >.work/tables.txt
echo "PASS. Tables are in .work/tables.txt"
