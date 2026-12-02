#!/usr/bin/env bash
set -euo pipefail
if (( $# != 2 && $# != 3 )); then
  echo "usage: bash replay.sh ORDER_CAPS.zip STOCK_SPLIT.zip [SOURCE_ROOT]" >&2
  exit 2
fi
src=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
leanbin=$(command -v "${LEAN_BIN:-lean}")
version=$("$leanbin" --version)
printf '%s\n' "$version"
grep -F 'version 4.28.0,' <<<"$version" >/dev/null
grep -F 'commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b' <<<"$version" >/dev/null
(cd "$src" && sha256sum --check --quiet SHA256SUMS)

work=$(mktemp -d "${TMPDIR:-/tmp}/d13-prestock.XXXXXXXX")
trap 'rm -rf -- "$work"' EXIT
python3 -B "$src/prepare.py" "$1" "$2" "$work" "${@:3}"
cp "$src"/*.lean "$work"
cd "$work"
export LEAN_PATH="$work"
opts=(-j 1 -M 1300 -DwarningAsError=true)
for m in StockData AnchorData Marked17 ArchivedControls; do
  "$leanbin" "${opts[@]}" -o "$m.olean" "$m.lean"
done
"$leanbin" "${opts[@]}" Audit.lean | tee audit.txt
python3 - <<'PY'
from pathlib import Path
import re

allowed = {"propext", "Classical.choice", "Quot.sound"}
names = [line.split()[-1] for line in Path("Audit.lean").read_text().splitlines()
         if line.startswith("#print axioms ")]
lines = Path("audit.txt").read_text().splitlines()
assert len(lines) == len(names), lines
for line,name in zip(lines,names):
    match = re.fullmatch(r"'([^']+)' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)", line)
    assert match is not None and match[1] == name, line
    assert not match[2] or set(match[2].split(", ")) <= allowed, line
print(f"Lean 4.28.0 verified {len(names)} declaration axiom checks")
PY
