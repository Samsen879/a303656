#!/usr/bin/env bash
# Replays every independent check used in REVIEW_WALL_WD3.md.
# Needs Python 3 with numpy, sympy (with mpmath) and networkx.  Total runtime about 4 minutes.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p outputs
for s in wall_params wall_m4_partition wall_m3 wall_toy_cover wall_trace_b15 wall_recovery \
         wd3_exponents wd3_witness_line wd3_primitive wd3_deletion37 wd3_matching \
         wd3_moments_height wd3_chebotarev; do
  start=$(date +%s)
  python3 "scripts/$s.py" > "outputs/$s.txt" 2>&1
  printf '%-22s %4ss  %s\n' "$s" "$(( $(date +%s) - start ))" "$(grep -E '^(ALL|TOTAL)|PASS$|FAIL$' "outputs/$s.txt" | tail -1)"
done
