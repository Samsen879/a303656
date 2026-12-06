#!/usr/bin/env bash
set -euo pipefail
if [ "$#" -ne 1 ]; then
  printf 'Usage: bash replay_complete_lanes.sh PINNED_3010_DIRECTORY\n' >&2
  exit 2
fi
source3010=$(cd -- "$1" && pwd)
here=$(cd -- "$(dirname -- "$0")" && pwd)
lean_bin=$(command -v "${LEAN:-lean}")
case "$lean_bin" in /*) ;; *) lean_bin="$PWD/$lean_bin" ;; esac
cd -- "$here"
sha256sum --quiet -c COMPLETE_LANES.sha256
sha256sum --quiet -c SHA256SUMS
version=$("$lean_bin" --version)
printf '%s\n' "$version"
case "$version" in
  *"version 4.28.0,"*"commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b,"*) ;;
  *) printf 'Expected Lean Std 4.28.0 release.\n' >&2; exit 1 ;;
esac

build=$(mktemp -d)
trap 'rm -rf -- "$build"' EXIT
for module in IntervalChain ModularFold ProgressionExclusion PrimeSupport OrderBridge Fermat D13J9 ProjectionArithmetic SignedProjection Lanes PartialBatch CompleteLanes ClosureControls; do
  cp -- "$module.lean" "$build/"
done
python3 -IB export_projection.py > "$build/ProjectionData.lean"
cmp -- ProjectionData.lean "$build/ProjectionData.lean"
python3 -IB export_prefix3010.py "$source3010" > "$build/Prefix3010Data.lean"
cd -- "$build"
sha256sum --quiet -c "$here/PREFIX3010.sha256"

export LEAN_PATH="$build"
for module in IntervalChain ModularFold ProgressionExclusion PrimeSupport OrderBridge Fermat D13J9 ProjectionArithmetic ProjectionData SignedProjection Lanes PartialBatch CompleteLanes Prefix3010Data; do
  if ! "$lean_bin" -j 1 -M 1300 -DwarningAsError=true -o "$module.olean" "$module.lean" > "$module.log" 2>&1; then
    cat "$module.log" >&2
    exit 1
  fi
done
"$lean_bin" -j 1 -M 1300 -DwarningAsError=true ClosureControls.lean | tee axioms.log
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
    if (bad || audited != 13) exit 1
    printf "Cold replay passed. Audited %d declarations.\n", audited
  }
' axioms.log
