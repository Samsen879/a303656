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
for module in D13 Descent GaussianExtract GaussianCoupled GaussianSynthesis GaussianSynthesisControl; do
    "$LEAN" -o "$module.olean" "$module.lean"
done
python3 verify-synthesis.py

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cat > "$tmp/Bad.lean" <<'LEAN_SOURCE'
import GaussianSynthesisControl
open GaussianSynthesisControl

-- Same target coefficients with the wrong Gaussian orientation.
example : flipped.re.den = 1 := by
  rw [flipped_denominator]
  decide
LEAN_SOURCE
if "$LEAN" "$tmp/Bad.lean" > "$tmp/bad.log" 2>&1; then
    echo 'ERROR: false orientation accepted' >&2
    exit 1
fi
grep -F 'error: Tactic `decide` proved that the proposition' "$tmp/bad.log" >/dev/null
cat "$tmp/bad.log"
echo 'PASS: deliberate orientation mutation rejected'
