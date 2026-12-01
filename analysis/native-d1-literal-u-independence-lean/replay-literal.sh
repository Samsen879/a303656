#!/bin/sh
set -eu
cd "$(dirname "$0")"
LEAN=${LEAN:-lean}
sh replay-prime.sh
export LEAN_PATH=.
"$LEAN" -o NativePrime.olean NativePrime.lean
"$LEAN" -o LiteralU.olean LiteralU.lean
"$LEAN" LiteralNative.lean

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
sed -e 's/34884, 46512, 69768/34884, 69768/' \
    -e '/^theorem divisor_in_stock/,$d' LiteralU.lean > "$tmp/MissingDivisor.lean"
printf '\nend LiteralU\n' >> "$tmp/MissingDivisor.lean"
if "$LEAN" "$tmp/MissingDivisor.lean" > "$tmp/missing.log" 2>&1; then
    echo 'ERROR: accepted table without the proper divisor 46512' >&2
    exit 1
fi
grep -F 'error: Tactic `decide` proved that the proposition' "$tmp/missing.log"
echo 'PASS: Lean rejected the omission of 46512 = 139536/3'
