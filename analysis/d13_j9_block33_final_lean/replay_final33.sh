#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -ne 5 ]; then
  printf 'Usage: bash replay_final33.sh NEXT32 AFTER3001 LAST CLIPPED FINAL\n' >&2
  exit 2
fi
sources=()
for dir in "$@"; do sources+=("$(cd -- "$dir" && pwd)"); done
here=$(cd -- "$(dirname -- "$0")" && pwd)
lean_bin=$(command -v "${LEAN:-lean}")
case "$lean_bin" in /*) ;; *) lean_bin="$PWD/$lean_bin" ;; esac
cd -- "$here"
for manifest in FINAL33.sha256 COMPLETE_LANES.sha256 AFTER3001.sha256 NEXT32.sha256 ROUND24.sha256 SHA256SUMS; do
  sha256sum --quiet -c "$manifest"
done
version=$("$lean_bin" --version)
printf '%s\n' "$version"
case "$version" in
  *"version 4.28.0,"*"commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b,"*) ;;
  *) printf 'Expected Lean Std 4.28.0 release.\n' >&2; exit 1 ;;
esac

build=$(mktemp -d)
trap 'rm -rf -- "$build"' EXIT
modules=(IntervalChain ModularFold ProgressionExclusion PrimeSupport OrderBridge Fermat D13J9 ProjectionArithmetic ProjectionData SignedProjection Lanes PartialBatch BatchData Batch BatchJoin RoundData Round24 BatchChain Next32Data Next32 After3001Data After3001 CompleteLanes Final33Data)
for module in "${modules[@]}" Final33; do
  case "$module" in Next32Data|After3001Data|Final33Data) ;; *) cp -- "$module.lean" "$build/" ;; esac
done
python3 -IB export_projection.py > "$build/ProjectionData.lean"
cmp -- ProjectionData.lean "$build/ProjectionData.lean"
python3 -IB export_batch.py > "$build/BatchData.lean"
cmp -- BatchData.lean "$build/BatchData.lean"
python3 -EsB export_round24.py > "$build/RoundData.lean"
cmp -- RoundData.lean "$build/RoundData.lean"
python3 -EsB export_next32.py "${sources[0]}" > "$build/Next32Data.lean"
python3 -EsB export_after3001.py "${sources[@]:0:2}" > "$build/After3001Data.lean"
python3 -EsB export_final33.py "${sources[@]:1:4}" > "$build/Final33Data.lean"
cd -- "$build"
for manifest in GENERATED32.sha256 GENERATED_AFTER3001.sha256 GENERATED_FINAL33.sha256; do
  sha256sum --quiet -c "$here/$manifest"
done
export LEAN_PATH="$build"
for module in "${modules[@]}"; do
  if ! "$lean_bin" -j 1 -M 1500 -DwarningAsError=true -o "$module.olean" "$module.lean" > "$module.log" 2>&1; then
    cat "$module.log" >&2
    exit 1
  fi
done
"$lean_bin" -j 1 -M 1500 -DwarningAsError=true Final33.lean | tee axioms.log
awk '
  /does not depend on any axioms$/ { audited++ }
  /depends on axioms: / {
    audited++
    sub(/^.*depends on axioms: \[/, "")
    sub(/\]$/, "")
    n = split($0, names, ", ")
    for (i = 1; i <= n; i++)
      if (names[i] != "propext" && names[i] != "Classical.choice" && names[i] != "Quot.sound") bad = 1
  }
  END {
    if (bad || audited != 19) exit 1
    printf "Cold replay passed. Audited %d declarations.\n", audited
  }
' axioms.log
