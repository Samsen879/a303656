#!/bin/sh
set -eu

bundle_dir=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
lean=${LEAN:-lean}
version=$("$lean" --version)
case "$version" in
  *"version 4.28.0,"*"commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b,"*) ;;
  *) printf 'Expected Lean 4.28.0, got %s\n' "$version" >&2; exit 2 ;;
esac
printf '%s\n' "$version"
(cd "$bundle_dir" && sha256sum -c SHA256SUMS)

build_dir=$(mktemp -d)
trap 'rm -rf -- "$build_dir"' EXIT
export LEAN_PATH="$build_dir"
for module in ClockLift ClockTower ClockPower QuadraticClockLift MovingOffset H91 NativeH91 LocalObstruction Inert OddValuation FiniteClockCRT OrdinaryRowBridge ValuationShells PeriodicCounts WeightedProfiles NativePair NativePairPeriods NativePairGates NativePairCounts; do
  "$lean" --root="$bundle_dir" -o "$build_dir/$module.olean" "$bundle_dir/$module.lean"
done
if ! "$lean" --root="$bundle_dir" -o "$build_dir/NativePairAudit.olean" "$bundle_dir/NativePairAudit.lean" > "$build_dir/axioms.log"; then
  cat "$build_dir/axioms.log"
  exit 1
fi
cat "$build_dir/axioms.log"
awk '
function check(line, count, i, names) {
  if (line !~ /\]$/) {
    pending = 1
    buffer = line
    return
  }
  pending = 0
  sub(/\]$/, "", line)
  gsub(/[[:space:]]/, "", line)
  count = split(line, names, ",")
  for (i = 1; i <= count; i++)
    if (names[i] != "propext" && names[i] != "Classical.choice" && names[i] != "Quot.sound")
      unexpected = 1
}
pending { check(buffer $0); next }
/ does not depend on any axioms$/ { checked++ }
/ depends on axioms: \[/ {
  checked++
  sub(/^.* depends on axioms: \[/, "")
  check($0)
}
END { if (checked != 29 || unexpected || pending) exit 1 }' "$build_dir/axioms.log"
"$lean" --root="$bundle_dir" --run "$bundle_dir/NativePairReplay.lean"
printf '%s\n' 'PASS native 223/727 common periods, valuation-one counts, and countercontrols, kernel axiom audit, and executable controls'
