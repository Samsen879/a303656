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
for module in D13 Descent GaussianExtract GaussianCoupled GaussianCoupledControl; do
    "$LEAN" -o "$module.olean" "$module.lean"
done
python3 verify-coupled.py

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cat > "$tmp/Bad.lean" <<'LEAN_SOURCE'
import GaussianCoupledControl
open GaussianCoupledControl
open GaussianExtract (nrm)

example : ((nrm 8 1 : Rat)*a).den ∣ (65 : Nat) := by
  rw [nontrivial_denominators.1]
  decide

example : (8450 : Int) ∣ 63*1410045880-16*3442232 := by
  have e : (63 : Int)*1410045880-16*3442232=88777814728 := by decide +kernel
  rw [e]
  decide
LEAN_SOURCE
if "$LEAN" "$tmp/Bad.lean" > "$tmp/bad.log" 2>&1; then
    echo 'ERROR: false control accepted' >&2
    exit 1
fi
test "$(grep -c -F 'error: Tactic `decide` proved that the proposition' "$tmp/bad.log")" -eq 2
cat "$tmp/bad.log"
echo 'PASS: both false mutations rejected'
