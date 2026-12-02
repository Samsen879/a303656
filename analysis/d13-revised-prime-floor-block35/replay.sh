#!/usr/bin/env bash
set -euo pipefail
if (( $# > 1 )); then
  echo "usage: bash replay.sh [pinned ancestry archive]" >&2
  exit 2
fi
src=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
leanbin=$(command -v "${LEAN_BIN:-lean}")
version=$("$leanbin" --version)
printf '%s\n' "$version"
grep -F 'version 4.28.0,' <<<"$version" >/dev/null
grep -F 'commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b' <<<"$version" >/dev/null
(cd "$src" && sha256sum --check --quiet SHA256SUMS)

work=$(mktemp -d "${TMPDIR:-/tmp}/d13-floor.XXXXXXXX")
trap 'rm -rf -- "$work"' EXIT
if (( $# == 1 )); then
  python3 "$src/certify_floor35.py" "$1" > "$work/FloorData.regenerated"
  cmp "$src/FloorData.lean" "$work/FloorData.regenerated"
  echo "pinned byte-exact native extraction passed"
fi
cp "$src"/Upstream/*.lean "$src"/*.lean "$work"
python3 "$src/certify_floor35.py" --pieces "$work"
cd "$work"
export LEAN_PATH="$work"
for module in ModularFold PrimeSupport OrderBridge Certificate BinaryCertificate IntervalChain \
  Ledger ReceiptContract StockCover RouteKernel RouteData StockData FactorRoute NativeFactorRoute \
  Fermat InverseOrder NativeOrderData NativeOrders ProgressionFloor FloorData FloorInputs \
  FloorParts{10..0} NativeFloor FloorControls FloorRoute; do
  "$leanbin" -j 1 -M 1300 -DwarningAsError=true -o "$module.olean" "$module.lean"
done
"$leanbin" -j 1 -M 1300 -DwarningAsError=true FloorAudit.lean | tee audit.txt
python3 - <<'PY'
from pathlib import Path
import re

allowed = {"propext", "Classical.choice", "Quot.sound"}
lines = Path("audit.txt").read_text().splitlines()
assert len(lines) == 13, lines
for line in lines:
    match = re.fullmatch(r"'D13PrimeFloor\.\w+' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)", line)
    assert match is not None, line
    axioms = set(match[1].split(", ")) if match[1] else set()
    assert axioms <= allowed, line
print("Lean 4.28.0 kernel replay and 13 declaration axiom checks passed")
PY
