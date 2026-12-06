#!/usr/bin/env bash
set -euo pipefail

here=$(cd -- "$(dirname -- "$0")" && pwd)
lean_bin=$(command -v "${LEAN:-lean}")
case "$lean_bin" in
  /*) ;;
  *) lean_bin="$PWD/$lean_bin" ;;
esac
cd -- "$here"
sha256sum --quiet -c ROUND24.sha256
sha256sum --quiet -c SHA256SUMS

version=$("$lean_bin" --version)
printf '%s\n' "$version"
case "$version" in
  *"version 4.28.0,"*"commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b,"*) ;;
  *) printf 'Expected the Lean 4.28.0 release.\n' >&2; exit 1 ;;
esac

build=$(mktemp -d)
trap 'rm -rf -- "$build"' EXIT
python3 -IB export_projection.py > "$build/ProjectionData.lean"
cmp -- ProjectionData.lean "$build/ProjectionData.lean"
python3 -IB export_batch.py > "$build/BatchData.lean"
cmp -- BatchData.lean "$build/BatchData.lean"
python3 -EsB export_round24.py > "$build/RoundData.lean"
cmp -- RoundData.lean "$build/RoundData.lean"
cp -- ./*.lean lean-toolchain "$build/"
cd -- "$build"
export LEAN_PATH="$build"

for module in IntervalChain ModularFold ProgressionExclusion PrimeSupport OrderBridge Fermat D13J9 ProjectionArithmetic ProjectionData SignedProjection Lanes PartialBatch BatchData Batch BatchJoin RoundData; do
  "$lean_bin" -j 1 -M 1300 -DwarningAsError=true -o "$module.olean" "$module.lean" >> prior.log
done
"$lean_bin" -j 1 -M 1300 -DwarningAsError=true Round24.lean | tee round24-axioms.log

awk '
  /does not depend on any axioms$/ { audited++ }
  /depends on axioms: / {
    audited++
    sub(/^.*depends on axioms: \[/, "")
    sub(/\]$/, "")
    n = split($0, names, ", ")
    for (i = 1; i <= n; i++)
      if (names[i] != "propext" && names[i] != "Classical.choice" && names[i] != "Quot.sound")
        bad = 1
  }
  END {
    if (bad || audited != 19) exit 1
    printf "Cold replay passed. Audited %d new declarations.\n", audited
  }
' round24-axioms.log
