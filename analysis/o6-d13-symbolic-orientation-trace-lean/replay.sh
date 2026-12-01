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
"$LEAN" Control.lean

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cat > "$tmp/Mutation.lean" <<'LEAN_SOURCE'
import D13
-- Wrongly flip -2*b in the original y numerator at the exact control.
example : (26 : Int) ∣ 2*55188+3*1107-13*(-2*130+3*6481) := by decide
-- Wrongly omit the extra normalized factor digit at k = 1.
example : (13 : Int) ∣ (353310319-390321727) ↔ (13 : Int) ∣ (270-10) := by decide
LEAN_SOURCE
if "$LEAN" "$tmp/Mutation.lean" >"$tmp/mutation.log" 2>&1; then
    echo 'ERROR: accepted a false mutation' >&2
    exit 1
fi
test "$(grep -c -F 'error: Tactic `decide` proved that the proposition' "$tmp/mutation.log")" -eq 2
grep -F 'error: Tactic `decide` proved that the proposition' "$tmp/mutation.log"
echo 'PASS: wrong original orientation and missing trace digit rejected'
