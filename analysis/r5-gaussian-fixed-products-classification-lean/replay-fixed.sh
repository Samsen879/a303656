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
for module in D13 Descent GaussianExtract GaussianCoupled GaussianFixed GaussianFixedControl; do
    "$LEAN" -o "$module.olean" "$module.lean"
done
python3 verify-fixed.py
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cat > "$tmp/Bad.lean" <<'LEAN_SOURCE'
import GaussianFixedControl

-- Same stock, allocation and ordinary parity. The first oriented congruence fails.
example : (338 : Int) ∣ -879864 := by decide
LEAN_SOURCE
if "$LEAN" "$tmp/Bad.lean" > "$tmp/log" 2>&1; then
    echo 'ERROR: false phase accepted' >&2
    exit 1
fi
grep -F 'error: Tactic `decide` proved that the proposition' "$tmp/log" >/dev/null
cat "$tmp/log"
echo 'PASS: deliberate orientation mutation rejected'
