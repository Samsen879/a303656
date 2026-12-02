#!/usr/bin/env bash
set -euo pipefail
case "$#" in
  1) if [[ "$1" == --lean-only ]]; then archive=""; else archive=$(realpath -- "$1"); fi ;;
  *) echo "Usage: bash replay.sh --lean-only | ANCESTRY_ZIP" >&2; exit 2 ;;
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
echo "$version"
build=$(mktemp -d)
trap 'rm -rf -- "$build"' EXIT
stock_dir=$(realpath -- "${STOCK_DIR:?Set STOCK_DIR to the pinned stock source}")
gaussian_dir=$(realpath -- "${GAUSSIAN_DIR:?Set GAUSSIAN_DIR to the pinned Gaussian source}")
(cd "$stock_dir" && sha256sum -c "$root/STOCK.sha256")
(cd "$gaussian_dir" && sha256sum -c "$root/GAUSSIAN.sha256")

if [[ -n "$archive" ]]; then
  python3 -B certify.py --ancestry "$archive" --emit json > "$build/archived.json"
  cmp chain.json "$build/archived.json"
  echo "Exact top-block integer, multiplicity, and all certificate rows match the pinned archive."
fi
python3 -B certify.py
python3 -B certify.py --emit lean > "$build/CertData.lean"
cmp CertData.lean "$build/CertData.lean"
python3 -B certify.py --emit inverses > "$build/InverseData.lean"
(cd "$build" && sha256sum -c "$root/INVERSES.sha256")

gaussian=(GateTable Kernel Gaussian AnchorData NativeAnchor)
stock=(StockSplit StockData NativeStock)
new=(CertKernel CertChecks CertSound TopBridge)
for module in "${gaussian[@]}"; do cp "$gaussian_dir/$module.lean" "$build"; done
for module in "${stock[@]}"; do cp "$stock_dir/$module.lean" "$build"; done
for module in "${new[@]}" AuditTop; do cp "$module.lean" "$build"; done
cd "$build"
export LEAN_PATH="$build"
opts=(-j 1 -M 1300 -DwarningAsError=true)
for module in "${gaussian[@]}" "${stock[@]}" CertKernel CertData InverseData CertChecks CertSound TopBridge; do
 "$lean_bin" "${opts[@]}" -o "$module.olean" "$module.lean"
done
"$lean_bin" "${opts[@]}" AuditTop.lean | tee audit.txt
python3 -B - <<'PY'
from pathlib import Path
import re

expected = [line.split()[-1] for line in Path("AuditTop.lean").read_text().splitlines()
            if line.startswith("#print axioms ")]
log = Path("audit.txt").read_text()
pattern = r"^'([^']+)' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])(?:\n|$)"
found = list(re.finditer(pattern, log, re.MULTILINE))
if [m[1] for m in found] != expected or "".join(m[0] for m in found) != log:
    raise SystemExit("Unexpected declaration audit")
for m in found:
    axioms = {name.strip() for name in (m[2] or "").split(",") if name.strip()}
    if not axioms <= {"propext", "Classical.choice", "Quot.sound"}:
        raise SystemExit(f"Unexpected axioms for {m[1]}: {axioms}")
print(f"Cold Lean replay passed with {len(found)} audited declarations.")
PY
