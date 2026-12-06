#!/bin/sh
set -eu
cd "$(dirname "$0")"
LEAN=${LEAN:-lean}
"$LEAN" --version
export LEAN_PATH=.
"$LEAN" -o Incidence.olean Incidence.lean
"$LEAN" -o Valuation.olean Valuation.lean
"$LEAN" Native.lean
python3 -O check.py

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
sed -e 's/956353, 5301533/956353, 5302369/' \
    -e 's/93605918933, 5729812041871/93605918933, 21013795739350/' \
    Native.lean > "$work/BadNative.lean"
if "$LEAN" "$work/BadNative.lean" > "$work/bad.log" 2>&1; then
    echo 'ERROR: incorrect last mark was accepted' >&2
    exit 1
fi
grep -F 'error: Tactic `decide` proved that the proposition' "$work/bad.log"
echo 'PASS: Lean rejected the near-number mark with its actual U residue'
