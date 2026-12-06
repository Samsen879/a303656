#!/usr/bin/env bash
set -euo pipefail
if (( $# < 4 || $# > 5 )); then
  echo "usage: bash replay.sh ORDER_CAPS.zip STOCK_SOURCE_DIR ASSEMBLED_SIX_FLOORS GAUSSIAN_SOURCE_DIR [CLOSED_FLOOR_BUILD]" >&2
  exit 2
fi
src=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
leanbin=$(command -v "${LEAN_BIN:-lean}")
version=$("$leanbin" --version)
printf '%s\n' "$version"
grep -F 'version 4.28.0,' <<<"$version" >/dev/null
grep -F 'commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b' <<<"$version" >/dev/null
(cd "$src" && sha256sum --check --quiet SHA256SUMS)
work=$(mktemp -d "${TMPDIR:-/tmp}/d13-source-allocation.XXXXXXXX")
trap 'rm -rf -- "$work"' EXIT
if (( $# == 5 )); then
  floorcache=$(realpath -- "$5")
  test -s "$floorcache/JoinInherited.olean"
  printf '%s  %s\n' 80e1a82a2fa1480453f9f720469acc10faa3430e03cf848e596b6fed197875f5 \
    "$floorcache/JoinInherited.lean" | sha256sum --check --quiet
fi
python3 -B "$src/prepare_replay.py" "$2" "$3" "$4" "$work"
python3 -B "$src/extract_p2.py" "$1" > "$work/P2Data.regen"
cmp "$work/P2Data.regen" "$src/P2Data.lean"
echo "Pinned p2 certificate data reproduced byte for byte"
cp "$src"/*.lean "$work"
cd "$work"
export LEAN_PATH="$work"
options=(-j 1 -M 1300 -DwarningAsError=true)
compile() {
  "$leanbin" "${options[@]}" -o "$1.olean" "$1.lean"
}
for module in ModularFold PrimeSupport OrderBridge Certificate BinaryCertificate Fermat \
  IntervalChain Ledger ReceiptContract StockCover RouteKernel Kernel Gaussian AnchorData \
  NativeAnchor StockSplit StockData NativeStock PrimeCertificate P2Data P2Prime StockAllocation; do
  compile "$module"
done
"$leanbin" "${options[@]}" Audit.lean | tee audit.txt
if (( $# == 5 )); then
  export LEAN_PATH="$work:$floorcache"
  compile AttachClosedFloor
  "$leanbin" "${options[@]}" AuditFloor.lean | tee -a audit.txt
fi
python3 - "$#" <<'PY'
from pathlib import Path
import re
import sys
allowed = {"propext", "Classical.choice", "Quot.sound"}
sources = ["Audit.lean"] + (["AuditFloor.lean"] if sys.argv[1] == "5" else [])
wanted = [line.split()[-1] for source in sources for line in Path(source).read_text().splitlines()
          if line.startswith("#print axioms ")]
lines = Path("audit.txt").read_text().splitlines()
assert len(lines) == len(wanted), lines
for line, name in zip(lines,wanted):
    match = re.fullmatch(r"'([^']+)' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)", line)
    assert match is not None and match[1] == name, line
    assert not match[2] or set(match[2].split(", ")) <= allowed, line
print(f"Lean 4.28.0 verified {len(wanted)} declaration axiom checks")
PY
