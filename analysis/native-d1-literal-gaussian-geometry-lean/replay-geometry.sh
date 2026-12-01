#!/bin/sh
set -eu
cd "$(dirname "$0")"
LEAN=${LEAN:-lean}
export LEAN_PATH=.
"$LEAN" --version
"$LEAN" -o LiteralU.olean LiteralU.lean
"$LEAN" -o LiteralGeometry.olean LiteralGeometry.lean

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cat > "$work/WrongSign.lean" <<'LEAN_SOURCE'
import LiteralGeometry
open LiteralGeometry
set_option maxRecDepth 20000
set_option maxHeartbeats 0
set_option exponentiation.threshold 200000

example : 25+LiteralU.U^2 = R.natAbs^2+minusCoord.natAbs^2+3^45220+5^2 := by
  decide +kernel
LEAN_SOURCE
if "$LEAN" "$work/WrongSign.lean" >"$work/wrong.log" 2>&1; then
    echo 'ERROR: accepted the minus coordinate at the smaller exponent' >&2
    exit 1
fi
grep -F 'error: Tactic `decide` proved that the proposition' "$work/wrong.log"
echo 'PASS: Lean rejected using be-ad with c=45220 on the same literal target'
