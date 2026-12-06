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
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for module in D13Finite D13Original D13FiniteControl; do
    "$LEAN" -o "$module.olean" "$module.lean" >> "$tmp/audit"
done
if grep -F sorryAx "$tmp/audit"; then
    echo 'ERROR: incomplete proof' >&2
    exit 1
fi
cat "$tmp/audit"
python3 verify-stock.py
cat > "$tmp/Bad.lean" <<'LEAN_SOURCE'
import D13FiniteControl
open D13Finite

-- Same fixed toy products and both heads, but this allocation is overheight.
example : determinantPass 432 31017 24 13 18 31017 44475=true := by
  decide +kernel

-- A one-tick inward rounding would silently change the physical domain.
example : ceiling 31449 44474 := by
  unfold ceiling
  decide +kernel
LEAN_SOURCE
if "$LEAN" "$tmp/Bad.lean" > "$tmp/log" 2>&1; then
    echo 'ERROR: false arithmetic accepted' >&2
    exit 1
fi
test "$(grep -c -F 'error: Tactic `decide` proved that the proposition' "$tmp/log")" -eq 2
cat "$tmp/log"
echo 'PASS: overheight allocation and inward ceiling rejected'
