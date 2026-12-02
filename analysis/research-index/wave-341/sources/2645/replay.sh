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
for mod in MovingOffset LocalObstruction Inert H91 OddValuation ClockLift ClockPower \
    H91Clock199 ClockTower QuadraticClockLift H91Depth199; do
  "$lean" --root="$bundle_dir" -o "$build_dir/$mod.olean" "$bundle_dir/$mod.lean"
done

"$lean" --root="$bundle_dir" "$bundle_dir/DepthControls.lean" > "$build_dir/axioms.log"
cat "$build_dir/axioms.log"
if grep -Eq 'sorryAx|Lean\.ofReduceBool|Lean\.trustCompiler' "$build_dir/axioms.log"; then
  printf '%s\n' 'Unexpected axiom in the Lean replay.' >&2
  exit 1
fi
printf '%s\n' \
  'PASS p=199 lifted roots 165, 12105, 2229761, 569632889' \
  'PASS exact valuations 2 at t=165 and 4 at t=2229761' \
  'PASS wrong third digit t=2269362 has valuation 3 and rules out rational offsets'
