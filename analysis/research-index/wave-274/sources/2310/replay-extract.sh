#!/bin/sh
set -eu
cd "$(dirname "$0")"
LEAN=${LEAN:-lean}
export LEAN_PATH=.
version=$("$LEAN" --version)
printf '%s\n' "$version"
case "$version" in
  *"version 4.28.0,"*"commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b,"*) ;;
  *) echo 'ERROR: expected pinned Lean 4.28.0' >&2; exit 1 ;;
esac

"$LEAN" -o D13.olean D13.lean
"$LEAN" -o Descent.olean Descent.lean
"$LEAN" -o GaussianExtract.olean GaussianExtract.lean
"$LEAN" GaussianExtractControl.lean
python3 verify-controls.py

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cat > "$tmp/Mutation.lean" <<'LEAN_SOURCE'
import GaussianExtractControl

-- False if one replaces the denominator bound gcd(65,d)=5 by denominator 1.
example : ((2 : Rat)/5).den = 1 := by
  have h : ((2 : Rat)/5).den = Int.gcd 65 5 := GaussianExtractControl.proper_bad_prime.1
  rw [h]
  change (5 : Nat) = 1
  decide

-- False if the other partner t is allowed to be rational without a new gate.
example : ((2 : Rat)/17).den ∣ (65 : Nat) := by
  rw [GaussianExtractControl.second_axis_boundary.1]
  decide
LEAN_SOURCE
"$LEAN" -o GaussianExtractControl.olean GaussianExtractControl.lean > "$tmp/audit"
if "$LEAN" "$tmp/Mutation.lean" > "$tmp/mutations" 2>&1; then
    echo 'ERROR: accepted a false mutation' >&2
    exit 1
fi
test "$(grep -c -F 'error: Tactic `decide` proved that the proposition' "$tmp/mutations")" -eq 2
cat "$tmp/mutations"
echo 'PASS: both false descent mutations rejected'
