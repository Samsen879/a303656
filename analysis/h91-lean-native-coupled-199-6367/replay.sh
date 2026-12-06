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
for mod in MovingOffset LocalObstruction Inert OddValuation H91 ClockLift ClockPower \
    ClockTower QuadraticClockLift CoupledClocks NativeH91 MarkedClock Cover2616; do
  "$lean" --root="$bundle_dir" -o "$build_dir/$mod.olean" "$bundle_dir/$mod.lean"
done

"$lean" --root="$bundle_dir" "$bundle_dir/Panel2616.lean" > "$build_dir/axioms.log"
cat "$build_dir/axioms.log"
if grep -Eq 'sorryAx|Lean\.ofReduceBool|Lean\.trustCompiler' "$build_dir/axioms.log"; then
  printf '%s\n' 'Unexpected axiom in the Lean replay.' >&2
  exit 1
fi
printf '%s\n' \
  'PASS full marked H91 residue class with the original earlier panel' \
  'PASS exact odd caps at 199 and 6367 on complementary digits' \
  'PASS coarse address has both valuations exactly two and retains the earlier panel'
