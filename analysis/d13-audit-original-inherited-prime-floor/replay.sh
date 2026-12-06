#!/usr/bin/env bash
set -euo pipefail
if (( $# != 2 )); then
  echo "usage: bash replay.sh archived-order-caps.zip assembled-six-floors-directory" >&2
  exit 2
fi
src=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
leanbin=$(command -v "${LEAN_BIN:-lean}")
version=$("$leanbin" --version)
printf '%s\n' "$version"
grep -F 'version 4.28.0,' <<<"$version" >/dev/null
grep -F 'commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b' <<<"$version" >/dev/null
(cd "$src" && sha256sum --check --quiet SHA256SUMS)
export PYTHONDONTWRITEBYTECODE=1
work=$(mktemp -d "${TMPDIR:-/tmp}/d13-old-floor.XXXXXXXX")
trap 'rm -rf -- "$work"' EXIT
python3 "$src/audit_floor.py" "$1" "$2" --generate "$work" --blocks 32 33 35
python3 - "$src" "$2" "$work" <<'PY'
from pathlib import Path
import sys
src, previous, target = map(Path,sys.argv[1:])
sys.path.insert(0,str(src))
from audit_floor import prior_source
for name, data in prior_source(previous).items():
    (target / Path(name).name).write_bytes(data)
for name in ("BaselineKernel","BaselineNative","BaselineAudit"):
    (target / (name+".lean")).write_bytes((src / (name+".lean")).read_bytes())
PY

cd "$work"
export LEAN_PATH="$work" leanbin
compile() {
  "$leanbin" -j 1 -M 1300 -DwarningAsError=true -o "$1.olean" "$1.lean"
}
build_block() {
  set -euo pipefail
  local b=$1 i
  local pieces=(Old"${b}"Part*.lean)
  compile "OldWindow$b"
  for ((i=${#pieces[@]}-1; i>=0; --i)); do
    compile "Old${b}Part$i"
  done
  echo "Inherited floor kernel checked for block $b"
}
export -f compile build_block
for module in ModularFold PrimeSupport OrderBridge Certificate BinaryCertificate IntervalChain \
  Ledger ReceiptContract StockCover RouteKernel RouteData StockData FactorRoute NativeFactorRoute \
  Fermat InverseOrder NativeOrderData NativeOrders ProgressionFloor FloorData FloorInputs PowerFloor \
  BaselineKernel; do
  compile "$module"
done
printf '%s\n' 32 33 35 | xargs -n 1 -P "${LEAN_BUILD_JOBS:-3}" bash -c 'build_block "$1"' _
compile BaselineNative
"$leanbin" -j 1 -M 1300 -DwarningAsError=true BaselineAudit.lean | tee audit.txt
python3 - <<'PY'
from pathlib import Path
import re
allowed = {"propext", "Classical.choice", "Quot.sound"}
lines = Path("audit.txt").read_text().splitlines()
assert len(lines) == 9, lines
for line in lines:
    match = re.fullmatch(r"'D13PrimeFloor\.\w+' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)", line)
    assert match is not None, line
    axioms = set(match[1].split(", ")) if match[1] else set()
    assert axioms <= allowed, line
print("Lean 4.28.0 checked three inherited lanes and audited 9 declarations")
PY
