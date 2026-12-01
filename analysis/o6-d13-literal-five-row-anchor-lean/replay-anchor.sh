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
for module in Incidence Valuation Native PrimeValuation NativePrime LiteralU LiteralNative LiteralGeometry LiteralCertificate D13 LiteralD13Anchor; do
    "$LEAN" -o "$module.olean" "$module.lean"
done

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cat > "$work/Unsplit.lean" <<'LEAN_SOURCE'
import LiteralD13Anchor
open OriginalD13 LiteralD13Anchor
set_option maxRecDepth 25000
set_option maxHeartbeats 0
set_option exponentiation.threshold 200000
-- Restore 647 to a, transferring it from b while preserving a*b.
example : xNumerator (a*647 : Nat) (b/647 : Nat) d e % 26 = 0 := by
  decide +kernel
LEAN_SOURCE
if "$LEAN" "$work/Unsplit.lean" >"$work/unsplit.log" 2>&1; then
    echo 'ERROR: accepted the unsplit original coordinate' >&2
    exit 1
fi
grep -F 'error: Tactic `decide` proved that the proposition' "$work/unsplit.log"
echo 'PASS: restoring 647 preserves a*b but fails the original coordinate gate'
