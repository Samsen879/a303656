#!/usr/bin/env bash
set -euo pipefail
case "$#" in
  0) prior_cache="" ;;
  2) [[ "$1" == --prior-cache ]] || { echo "Expected --prior-cache" >&2; exit 2; }
     prior_cache=$(cd -- "$2" && pwd) ;;
  *) echo "Usage: bash replay.sh [--prior-cache DIRECTORY]" >&2; exit 2 ;;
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
cp Upstream/*.lean "$build"
cp FactorRoute.lean NativeFactorRoute.lean RouteControls.lean Audit.lean \
  AttachRoute.lean AuditAttach.lean "$build"
if [[ -n "$prior_cache" ]]; then
  (cd "$prior_cache" && sha256sum -c "$root/CACHE-PINS.sha256")
fi
cd "$build"
export LEAN_PATH="$build"
opts=(-j 1 -M 1300 -DwarningAsError=true)
for mod in IntervalChain Ledger ModularFold ReceiptContract StockCover RouteKernel RouteData \
  PrimeSupport StockData FactorRoute NativeFactorRoute RouteControls; do
 "$lean_bin" "${opts[@]}" -o "$mod.olean" "$mod.lean"
done
"$lean_bin" "${opts[@]}" Audit.lean | tee Audit.log
if [[ -n "$prior_cache" ]]; then
  export LEAN_PATH="$build:$prior_cache"
  "$lean_bin" "${opts[@]}" -o AttachRoute.olean AttachRoute.lean
  "$lean_bin" "${opts[@]}" AuditAttach.lean | tee AuditAttach.log
  echo "The new theorem supplies the exact previous NativeRouteAllocation proposition."
fi
python3 -B - <<'PY'
from pathlib import Path
import re

pat = r"^'([^']+)' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])(?:\n|$)"
total = 0
for name in ("Audit", "AuditAttach"):
    path = Path(f"{name}.log")
    if not path.exists():
        continue
    expected = [line.split()[-1] for line in Path(f"{name}.lean").read_text().splitlines()
                if line.startswith("#print axioms ")]
    log = path.read_text()
    entries = list(re.finditer(pat, log, re.MULTILINE))
    if [m[1] for m in entries] != expected or "".join(m[0] for m in entries) != log:
        raise SystemExit(f"Unexpected declaration audit: {name}")
    for match in entries:
        axioms = {name.strip() for name in (match[2] or "").split(",") if name.strip()}
        if not axioms <= {"propext", "Classical.choice", "Quot.sound"}:
            raise SystemExit(f"Unexpected axioms for {match[1]}: {axioms}")
    total += len(entries)
print(f"Cold source replay passed with {total} audited declarations.")
PY
