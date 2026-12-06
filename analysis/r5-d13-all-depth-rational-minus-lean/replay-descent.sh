#!/bin/sh
set -eu
cd "$(dirname "$0")"
LEAN=${LEAN:-lean}
export LEAN_PATH=.
version=$("$LEAN" --version)
printf '%s\n' "$version"
case "$version" in
  *"version 4.28.0,"*"commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b,"*) ;;
  *) echo 'ERROR: expected the pinned Lean 4.28.0 build' >&2; exit 1 ;;
esac

"$LEAN" -o D13.olean D13.lean
"$LEAN" -o Descent.olean Descent.lean
"$LEAN" DescentControl.lean
for module in Incidence Valuation Native PrimeValuation NativePrime LiteralU LiteralNative LiteralGeometry LiteralCertificate LiteralD13Anchor; do
    "$LEAN" -o "$module.olean" "$module.lean"
done
"$LEAN" LiteralDescent.lean

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cat > "$tmp/BadDescent.lean" <<'LEAN_SOURCE'
import Descent
open D13Descent
-- At the P- only fixture, P+ has a noninteger real coordinate.
example : (pPlus (2/13) 26 1 3).re.den = 1 := by
  have exact_den : (pPlus (2/13) 26 1 3).re.den = 13 := by decide +kernel
  rw [exact_den]
  decide
-- Both outputs are integral after removing the unit guard, but a is not.
example : ((2 : Rat)/13).den = 1 := by
  have exact_den : ((2 : Rat)/13).den = 13 := by decide +kernel
  rw [exact_den]
  decide
LEAN_SOURCE
if "$LEAN" "$tmp/BadDescent.lean" > "$tmp/bad.log" 2>&1; then
    echo 'ERROR: accepted a false descent mutation' >&2
    exit 1
fi
test "$(grep -c -F 'error: Tactic `decide` proved that the proposition' "$tmp/bad.log")" -eq 2
grep -F 'error: Tactic `decide` proved that the proposition' "$tmp/bad.log"
echo 'PASS: one-output and nonunit-S mutations rejected'
