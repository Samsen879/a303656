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

for module in Incidence Valuation Native PrimeValuation NativePrime LiteralU LiteralNative LiteralGeometry LiteralCertificate; do
    "$LEAN" -o "$module.olean" "$module.lean"
done

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cat > "$tmp/WrongPrime.lean" <<'LEAN_SOURCE'
import LiteralCertificate
open SevenRows.Native
set_option maxRecDepth 20000
set_option maxHeartbeats 0
set_option exponentiation.threshold 200000

-- Replace the first inert-panel prime 7 by 47 at column 2 (c = 13260).
example : 0 < (literalRemainder 2).val % 47 := by
  decide +kernel
LEAN_SOURCE
if "$LEAN" "$tmp/WrongPrime.lean" > "$tmp/wrong.log" 2>&1; then
    echo 'ERROR: accepted the replacement prime at the failing cell' >&2
    exit 1
fi
grep -F 'error: Tactic `decide` proved that the proposition' "$tmp/wrong.log"
echo 'PASS: Lean rejected replacing 7 by 47 at c = 13260'

python3 -O - <<'PY'
from check import native_u, require
u = native_u()
primes = (7, 11, 19, 23, 31, 101399)
exponents = (20748, 45220, 13260, 184756, 15708, 20020, 12540)
rows = [[(pow(u, 2, p) - pow(3, c, p)) % p for c in exponents] for p in primes]
require(all(all(row) for row in rows), "inert panel")
require((pow(u, 2, 47) - pow(3, 13260, 47)) % 47 == 0, "replacement prime")
print("Python independently rebuilt U and obtained:", rows)
PY
