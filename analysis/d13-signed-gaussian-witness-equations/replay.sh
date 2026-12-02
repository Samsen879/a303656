#!/usr/bin/env bash
set -euo pipefail
case "$#" in
  1) [[ "$1" == --lean-only ]] || { echo "Expected --lean-only" >&2; exit 2; } ;;
  2) ancestry=$(realpath -- "$1")
     verifier=$(realpath -- "$2") ;;
  *) echo "Usage: bash replay.sh --lean-only | ANCESTRY_ZIP NATIVE_VERIFIER" >&2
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
echo "$version"
build=$(mktemp -d)
trap 'rm -rf -- "$build"' EXIT
if [[ "$#" == 2 ]]; then
  python3 -B extract_anchor.py "$ancestry" "$verifier" > "$build/generated.lean"
  cmp AnchorData.lean "$build/generated.lean"
  echo "Exact pinned anchor coordinates and native arithmetic reproduced."
else
  echo "Lean-only replay uses the bundled exact anchor data."
fi
modules=(GateTable Kernel Gaussian AnchorData NativeAnchor Controls)
for module in "${modules[@]}" Audit; do
  cp "$module.lean" "$build"
done
cd "$build"
export LEAN_PATH="$build"
opts=(-j 1 -M 1300 -DwarningAsError=true)
for module in "${modules[@]}"; do
  "$lean_bin" "${opts[@]}" -o "$module.olean" "$module.lean"
done
"$lean_bin" "${opts[@]}" Audit.lean | tee audit.txt
python3 -B - <<'PY'
from pathlib import Path
import re

expected = [line.split()[-1] for line in Path("Audit.lean").read_text().splitlines()
            if line.startswith("#print axioms ")]
log = Path("audit.txt").read_text()
pattern = r"^'([^']+)' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])(?:\n|$)"
found = list(re.finditer(pattern, log, re.MULTILINE))
if [m[1] for m in found] != expected or "".join(m[0] for m in found) != log:
    raise SystemExit("Unexpected declaration report")
for m in found:
    axioms = {name.strip() for name in (m[2] or "").split(",") if name.strip()}
    if not axioms <= {"propext", "Classical.choice", "Quot.sound"}:
        raise SystemExit(f"Unexpected axioms for {m[1]}: {axioms}")
print(f"Cold Lean replay passed with {len(found)} audited declarations.")
PY
