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

"$LEAN" -o Height.olean Height.lean
"$LEAN" HeightControl.lean
for module in Incidence Valuation Native PrimeValuation NativePrime LiteralU LiteralNative LiteralGeometry LiteralCertificate D13 LiteralD13Anchor; do
    "$LEAN" -o "$module.olean" "$module.lean"
done
"$LEAN" LiteralHeight.lean

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cat > "$tmp/BadEndpoint.lean" <<'LEAN_SOURCE'
import Height
open D13Height

-- Drop the -1 before division at a genuine equality in the quartic gate.
example : (25+9^2 < 25+13^2 ∧ 25+13^2 ≤ 2*(25+9^2)) ↔ 1+1 ≤ 1 ∧ 1 ≤ 1 := by
  decide
-- Give an outward-rounded square root of the zero discriminant.
example : SquareFloor (delta 13 338) 1 := by
  unfold SquareFloor delta
  decide
LEAN_SOURCE
if "$LEAN" "$tmp/BadEndpoint.lean" > "$tmp/bad.log" 2>&1; then
    echo 'ERROR: accepted a height mutation' >&2
    exit 1
fi
test "$(grep -c -F 'error: Tactic `decide` proved that the proposition' "$tmp/bad.log")" -eq 2
grep -F 'error: Tactic `decide` proved that the proposition' "$tmp/bad.log"
echo 'PASS: missing lower-endpoint subtraction and false discriminant root rejected'
