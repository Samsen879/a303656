#!/usr/bin/env bash
set -euo pipefail
if (( $# > 1 )); then
  echo "usage: bash replay.sh [pinned ancestry ZIP]" >&2
  exit 2
fi
src=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
leanbin=$(command -v "${LEAN_BIN:-lean}")
version=$("$leanbin" --version)
printf '%s\n' "$version"
grep -F 'version 4.28.0,' <<<"$version" >/dev/null
grep -F 'commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b' <<<"$version" >/dev/null
(cd "$src" && sha256sum -c --quiet SHA256SUMS)

export PYTHONDONTWRITEBYTECODE=1
work=$(mktemp -d "${TMPDIR:-/tmp}/d13-six-floor.XXXXXXXX")
trap 'rm -rf -- "$work"' EXIT
if (( $# == 1 )); then
  python3 "$src/certify_five.py" bind-ancestry "$1"
  python3 "$src/certify_floor35.py" "$1" > "$work/FloorData.regenerated"
  cmp "$src/FloorData.lean" "$work/FloorData.regenerated"
  echo "pinned byte-exact native extraction passed"
fi
cp "$src"/Upstream/*.lean "$src"/*.lean "$work"
python3 "$src/certify_floor35.py" --pieces "$work"
python3 "$src/certify_five.py" generate "$work" 29 30 31 32 33

cd "$work"
export LEAN_PATH="$work" leanbin
compile() {
  "$leanbin" -j 1 -M 1300 -DwarningAsError=true -o "$1.olean" "$1.lean"
}
build_block() {
  set -euo pipefail
  local b=$1 i
  local pieces=(Block"${b}"Part*.lean)
  compile "Window$b"
  for ((i=${#pieces[@]}-1; i>=0; --i)); do
    compile "Block${b}Part$i"
  done
  echo "Block $b complete"
}
export -f compile build_block
for module in ModularFold PrimeSupport OrderBridge Certificate BinaryCertificate IntervalChain \
  Ledger ReceiptContract StockCover RouteKernel RouteData StockData FactorRoute NativeFactorRoute \
  Fermat InverseOrder NativeOrderData NativeOrders ProgressionFloor FloorData FloorInputs PowerFloor SixWindows; do
  compile "$module"
done
printf '%s\n' 29 30 31 32 33 | xargs -n 1 -P "${LEAN_BUILD_JOBS:-3}" bash -c 'build_block "$1"' _
for module in FloorParts{10..0} NativeFloor FloorControls FloorRoute SixFloor; do
  compile "$module"
done
"$leanbin" -j 1 -M 1300 -DwarningAsError=true SixAudit.lean | tee audit.txt
python3 - <<'PY'
from pathlib import Path
import re

allowed = {"propext", "Classical.choice", "Quot.sound"}
lines = Path("audit.txt").read_text().splitlines()
assert len(lines) == 15, lines
for line in lines:
    match = re.fullmatch(r"'D13PrimeFloor\.\w+' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)", line)
    assert match is not None, line
    axioms = set(match[1].split(", ")) if match[1] else set()
    assert axioms <= allowed, line
print("Lean 4.28.0 kernel replay and 15 declaration axiom checks passed")
PY
