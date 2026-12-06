#!/usr/bin/env bash
set -euo pipefail
if [ "$#" -ne 2 ]; then
  printf 'Usage: bash replay_transfer3021.sh PINNED_3021_DIR PUBLIC_INPUTS\n' >&2
  exit 2
fi
scope_dir=$(cd -- "$1" && pwd)
sources=$(cd -- "$2" && pwd)
here=$(cd -- "$(dirname -- "$0")" && pwd)
lean_bin=$(command -v "${LEAN:-lean}")
case "$lean_bin" in /*) ;; *) lean_bin="$PWD/$lean_bin" ;; esac
cd -- "$here"
sha256sum --quiet -c TRANSFER3021.sha256
sha256sum --quiet -c SHA256SUMS
version=$("$lean_bin" --version)
printf '%s\n' "$version"
case "$version" in
  *"version 4.28.0,"*"commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b,"*) ;;
  *) printf 'Expected Lean Std 4.28.0 release.\n' >&2; exit 1 ;;
esac

build=$(mktemp -d)
trap 'rm -rf -- "$build"' EXIT
modules=(IntervalChain ModularFold ProgressionExclusion PrimeSupport OrderBridge Fermat D13J9 ProjectionArithmetic ProjectionData SignedProjection Lanes CoverTransfer Transfer3021Data)
for module in "${modules[@]}" Transfer3021; do
  case "$module" in Transfer3021Data) ;; *) cp -- "$module.lean" "$build/" ;; esac
done
python3 -IB export_projection.py > "$build/ProjectionData.lean"
cmp -- ProjectionData.lean "$build/ProjectionData.lean"
python3 -IB export_transfer3021.py "$scope_dir" "$sources" > "$build/Transfer3021Data.lean"
cd -- "$build"
sha256sum --quiet -c "$here/GENERATED_TRANSFER3021.sha256"
export LEAN_PATH="$build"
for module in "${modules[@]}"; do
  if ! "$lean_bin" -j 1 -M 1400 -DwarningAsError=true -o "$module.olean" "$module.lean" > "$module.log" 2>&1; then
    cat "$module.log" >&2
    exit 1
  fi
done
"$lean_bin" -j 1 -M 1400 -DwarningAsError=true Transfer3021.lean | tee axioms.log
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
    if (bad || audited != 17) exit 1
    printf "Cold replay passed. Audited %d declarations.\n", audited
  }
' axioms.log
