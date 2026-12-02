#!/usr/bin/env bash
set -euo pipefail
case "$#" in
  1) [[ "$1" == --lean-only ]] || { echo "Expected --lean-only" >&2; exit 2; } ;;
  3) ancestry=$(realpath -- "$1")
     verifier=$(realpath -- "$2")
     row=$(realpath -- "$3") ;;
  *) echo "Usage: bash replay.sh --lean-only | ANCESTRY_ZIP NATIVE_VERIFIER RANK_RAW_ZIP" >&2; exit 2 ;;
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
old="$build/previous"
mkdir "$old"
dep=$(realpath -- "${GAUSSIAN_DIR:?Set GAUSSIAN_DIR to the pinned Gaussian source directory}")
(cd "$dep" && sha256sum -c "$root/UPSTREAM.sha256")
for f in GateTable.lean Kernel.lean Gaussian.lean AnchorData.lean NativeAnchor.lean extract_anchor.py SOURCE-PINS.json; do
  cp "$dep/$f" "$old/"
done
if [[ "$#" == 3 ]]; then
  python3 -B extract_stock.py "$old" "$ancestry" "$verifier" "$row" > "$build/regenerated.lean"
  cmp StockData.lean "$build/regenerated.lean"
  echo "Pinned factor partition, rank and archived controls reproduced byte-for-byte."
else
  echo "Lean-only replay uses the bundled exact stock data."
fi
older=(GateTable Kernel Gaussian AnchorData NativeAnchor)
newer=(StockSplit StockData NativeStock ControlsSplit)
for module in "${older[@]}"; do cp "$old/$module.lean" "$build"; done
for module in "${newer[@]}" AuditSplit; do cp "$module.lean" "$build"; done
cd "$build"
export LEAN_PATH="$build"
opts=(-j 1 -M 1300 -DwarningAsError=true)
for module in "${older[@]}" "${newer[@]}"; do
 "$lean_bin" "${opts[@]}" -o "$module.olean" "$module.lean"
done
"$lean_bin" "${opts[@]}" AuditSplit.lean | tee audit.txt
python3 -B - <<'PY'
from pathlib import Path
import re

wanted = [line.split()[-1] for line in Path("AuditSplit.lean").read_text().splitlines()
          if line.startswith("#print axioms ")]
log = Path("audit.txt").read_text()
pattern = r"^'([^']+)' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])(?:\n|$)"
found = list(re.finditer(pattern, log, re.MULTILINE))
if wanted != [m[1] for m in found] or "".join(m[0] for m in found) != log:
    raise SystemExit("Unexpected declaration audit")
for match in found:
    axioms = {name.strip() for name in (match[2] or "").split(",") if name.strip()}
    if not axioms <= {"propext", "Quot.sound"}:
        raise SystemExit(f"Unexpected axioms for {match[1]}: {axioms}")
print(f"Cold Lean replay passed with {len(found)} audited declarations.")
PY
