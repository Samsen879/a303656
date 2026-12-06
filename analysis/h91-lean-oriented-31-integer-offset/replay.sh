#!/bin/sh
set -eu

bundle_dir=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
lean=${LEAN:-lean}
version=$("$lean" --version)
case "$version" in
  *"version 4.28.0,"*"commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b,"*) ;;
  *) printf '%s\n' 'Expected the official Lean 4.28.0 release.' >&2; exit 2 ;;
esac

printf '%s\n' "$version"
(cd "$bundle_dir" && sha256sum -c SHA256SUMS)
build_dir=$(mktemp -d)
trap 'rm -rf -- "$build_dir"' EXIT
export LEAN_PATH="$build_dir"

for mod in MovingOffset LocalObstruction H91 NormComposition TwoSquareDescent H91TwoSquares \
    ClockLift ClockPower Mod31 OrientedOffset OffsetMatch Unit31 UnitAction31 Upgrade31 \
    Norm11Grid Norm11Descent H91Oriented31; do
  "$lean" --root="$bundle_dir" -o "$build_dir/$mod.olean" "$bundle_dir/$mod.lean"
done

"$lean" --root="$bundle_dir" "$bundle_dir/OrientedControls.lean" > "$build_dir/axioms.log"
cat "$build_dir/axioms.log"
if grep -Eq 'sorryAx|Lean\.ofReduceBool|Lean\.trustCompiler' "$build_dir/axioms.log"; then
  printf '%s\n' 'Unexpected axiom in the Lean replay.' >&2
  exit 1
fi
printf '%s\n' 'PASS full oriented integer-offset theorem, all-depth lifts, and real controls'
