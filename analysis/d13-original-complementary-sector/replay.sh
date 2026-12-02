#!/usr/bin/env bash
set -euo pipefail
if (( $# < 5 || $# > 6 )); then
  echo "usage: bash replay.sh ORDER_CAPS.zip STOCK_DIR ASSEMBLED_FLOORS GAUSSIAN_DIR SOURCE_ALLOCATION_DIR [STOCK_CACHE]" >&2
  exit 2
fi
src=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
leanbin=$(command -v "${LEAN_BIN:-lean}")
version=$("$leanbin" --version)
printf '%s\n' "$version"
grep -F 'version 4.28.0,' <<<"$version" >/dev/null
grep -F 'commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b' <<<"$version" >/dev/null
(cd "$src" && sha256sum --check --quiet SHA256SUMS)
work=$(mktemp -d "${TMPDIR:-/tmp}/d13-candidate-sector.XXXXXXXX")
trap 'rm -rf -- "$work"' EXIT

stockcache=
if (( $# == 6 )); then
  stockcache=$(realpath -- "$6")
fi
alloc=$(realpath -- "$5")
(cd "$alloc" && sha256sum -c "$src/SOURCE-ALLOCATION.sha256")
cp "$alloc/prepare_replay.py" "$alloc/UPSTREAM-SOURCE.json" "$work"
if [[ -n "$stockcache" ]]; then
  test -s "$stockcache/StockAllocation.olean"
  cmp "$stockcache/StockAllocation.lean" "$alloc/StockAllocation.lean"
fi
python3 -B "$work/prepare_replay.py" "$2" "$3" "$4" "$work"
python3 -B "$src/audit_archives.py" "$1" "$work"
cp "$src"/*.lean "$work"
cd "$work"
export LEAN_PATH="$work"
opts=(-j 1 -M 1300 -DwarningAsError=true)
compile() {
  "$leanbin" "${opts[@]}" -o "$1.olean" "$1.lean"
}
for module in ModularFold PrimeSupport OrderBridge Certificate BinaryCertificate Fermat \
  IntervalChain Ledger ReceiptContract StockCover RouteKernel Kernel Gaussian AnchorData \
  NativeAnchor StockSplit StockData NativeStock CandidateSector; do
  compile "$module"
done
"$leanbin" "${opts[@]}" Audit.lean | tee audit.txt
if [[ -n $stockcache ]]; then
  export LEAN_PATH="$work:$stockcache"
  compile AttachStockEquivalence
  "$leanbin" "${opts[@]}" AuditStock.lean | tee -a audit.txt
fi
python3 - "$#" <<'PY'
from pathlib import Path
import re
import sys

allowed = {"propext", "Classical.choice", "Quot.sound"}
sources = ["Audit.lean"] + (["AuditStock.lean"] if sys.argv[1] == "6" else [])
names = [line.split()[-1] for src in sources for line in Path(src).read_text().splitlines()
         if line.startswith("#print axioms ")]
lines = Path("audit.txt").read_text().splitlines()
assert len(lines) == len(names), lines
for line,wanted in zip(lines,names):
    match = re.fullmatch(r"'([^']+)' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)", line)
    assert match is not None and match[1] == wanted, line
    assert not match[2] or set(match[2].split(", ")) <= allowed, line
print(f"Lean 4.28.0 verified {len(names)} declaration axiom checks")
PY
