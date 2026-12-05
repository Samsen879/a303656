#!/usr/bin/env bash
# Extract the six ACP certificates reviewed here from PR #50 (commit 4548059, not yet on main)
# and verify them against INPUTS.sha256. Run inside a clone of Samsen879/a303656.
# Usage: fetch_acp_certs.sh <outdir>
set -euo pipefail
OUT=${1:?usage: fetch_acp_certs.sh <outdir>}
HERE=$(cd "$(dirname "$0")/.." && pwd)
SHA=4548059e32dbbec29cc6bf597bea3591698a380c
SRC=analysis/acp_wave2_2026_11_16/source/acp_packet/certs
if ! git cat-file -e "$SHA^{commit}" 2>/dev/null; then
  git fetch --depth=1 origin "$SHA" 2>/dev/null || git fetch --depth=1 origin pull/50/head
fi
mkdir -p "$OUT"
for f in catalogue_B32768.json weights_B32768.json nu_B16384_N45_c00.json \
         nu_B16384_N45_c01.json nu_B16384_N45_c10.json nu_B16384_N45_c11.json; do
  git show "$SHA:$SRC/$f" > "$OUT/$f"
done
(cd "$OUT" && sha256sum -c "$HERE/INPUTS.sha256")
