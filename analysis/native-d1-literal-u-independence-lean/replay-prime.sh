#!/bin/sh
set -eu
cd "$(dirname "$0")"
LEAN=${LEAN:-lean}
sh replay.sh
export LEAN_PATH=.
"$LEAN" -o Native.olean Native.lean
"$LEAN" -o PrimeValuation.olean PrimeValuation.lean
"$LEAN" NativePrime.lean

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
sed 's/977, 2302/977, 2301/' NativePrime.lean > "$work/ShortTrial.lean"
if "$LEAN" "$work/ShortTrial.lean" >"$work/short.log" 2>&1; then
    echo 'ERROR: accepted incomplete trial-division range' >&2
    exit 1
fi
grep -F 'error: Tactic `decide` proved that the proposition' "$work/short.log"
echo 'PASS: Lean rejected shortening the final trial bound from 2302 to 2301'
