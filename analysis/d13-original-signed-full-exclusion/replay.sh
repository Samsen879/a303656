#!/usr/bin/env bash
set -euo pipefail

case "$#" in
  1) [[ "$1" == --lean-only ]] || { echo "Expected --lean-only" >&2; exit 2; } ;;
  6) archives=$(cd -- "$1" && pwd)
     ancestry=$(realpath -- "$2")
     verifier=$(realpath -- "$3")
     phase10=$(realpath -- "$4")
     routes=$(realpath -- "$5")
     gate19=$(realpath -- "$6") ;;
  *) echo "Usage: bash replay.sh --lean-only | ARCHIVES ANCESTRY VERIFIER PHASE10 ROUTES_ZIP GATE19_ZIP" >&2
     exit 2 ;;
esac

lean_bin=$(command -v "${LEAN_BIN:-lean}")
root=$(cd -- "$(dirname -- "$0")" && pwd)
cd "$root"
sha256sum -c SHA256SUMS
version=$("$lean_bin" --version)
case "$version" in
  "Lean (version 4.28.0, "*", commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b, Release)") ;;
  *) echo "Incorrect Lean version: $version" >&2; exit 2 ;;
esac
printf '%s\n' "$version"

build=$(mktemp -d)
trap 'rm -rf -- "$build"' EXIT
python3 -B prepare.py "$build"
receipts="$build/receipts"
gates="$build/gates"
src="$build/src"
if [[ "$#" == 6 ]]; then
  raw="$archives/D13_fixed_U_qp3_j10_s1_sixth_raw.zip"
  python3 -B "$receipts/export_products.py" "$archives" > "$build/FinalData.lean"
  cmp "$receipts/FinalData.lean" "$build/FinalData.lean"
  python3 -B "$receipts/export_products.py" "$archives" --format ids > "$build/clip-receipts.tsv"
  (cd "$build" && sha256sum -c "$receipts/CLIP-RECEIPTS.sha256")
  python3 -B "$gates/extract_gate19.py" "$raw" "$ancestry" "$verifier" "$phase10" \
    "$routes" > "$build/NativeData.lean"
  cmp "$gates/NativeData.lean" "$build/NativeData.lean"
  python3 -B "$gates/extract_gate17.py" "$raw" "$ancestry" "$verifier" "$phase10" \
    "$routes" "$gate19" > "$build/Data17.lean"
  cmp "$gates/Data17.lean" "$build/Data17.lean"
  python3 -B extract_window.py "$gates" "$raw" "$ancestry" "$verifier" > "$build/WindowData.lean"
  cmp WindowData.lean "$build/WindowData.lean"
  echo "Pinned receipt identities, grouped folds, both late gates, and physical cut reproduced."
else
  echo "Lean-only replay uses the pinned upstream reductions."
fi

mkdir "$build/oleans"
export LEAN_PATH="$build/oleans"
opts=(-j 1 -M 1300 -DwarningAsError=true --root="$src")
for mod in IntervalChain Ledger ModularFold ReceiptContract StockCover RouteKernel RouteData RouteProofs \
  PrimeSupport OrderBridge Certificate BinaryCertificate OrderData OrderProofs PublishedData Composition \
  RunExpansion FinalData FullProofs Kernel NativeData Native Data17 Gate17 Controls17 WindowData Window Bridge BridgeControls; do
  "$lean_bin" "${opts[@]}" -o "$LEAN_PATH/$mod.olean" "$src/$mod.lean"
done
for audit in Audit Audit17 BridgeAudit; do
  "$lean_bin" "${opts[@]}" "$src/$audit.lean" | tee "$build/$audit.log"
done
python3 -B - "$src" "$build" <<'PY'
from pathlib import Path
import re
import sys

src, build = map(Path, sys.argv[1:])
validated = 0
pattern = re.compile(r"^'([^']+)' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])(?:\n|$)",
                     re.MULTILINE)
for audit in ("Audit", "Audit17", "BridgeAudit"):
    expected_names = [line.split()[-1] for line in (src / f"{audit}.lean").read_text().splitlines()
                      if line.startswith("#print axioms ")]
    log = (build / f"{audit}.log").read_text()
    found = list(pattern.finditer(log))
    if [m[1] for m in found] != expected_names or "".join(m[0] for m in found) != log:
        raise SystemExit(f"Unexpected declaration report: {audit}")
    for m in found:
        axioms = {name.strip() for name in (m[2] or "").split(",") if name.strip()}
        if not axioms <= {"propext", "Classical.choice", "Quot.sound"}:
            raise SystemExit(f"Unexpected axioms for {m[1]}: {axioms}")
    validated += len(found)
print(f"Cold Lean replay and declaration audit passed ({validated} declarations).")
PY
"$lean_bin" "${opts[@]}" --run "$src/Replay.lean"
