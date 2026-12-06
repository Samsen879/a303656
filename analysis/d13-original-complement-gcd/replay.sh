#!/usr/bin/env bash
set -euo pipefail
if (( $# != 2 && $# != 5 )); then
  echo "usage: bash replay.sh ORDER_CAPS.zip STOCK_SPLIT.zip [SECTOR_CACHE ALLOCATION_CACHE ROUTE_CACHE]" >&2
  exit 2
fi
src=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
leanbin=$(command -v "${LEAN_BIN:-lean}")
version=$("$leanbin" --version)
printf '%s\n' "$version"
grep -F 'version 4.28.0,' <<<"$version" >/dev/null
grep -F 'commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b' <<<"$version" >/dev/null
(cd "$src" && sha256sum --check --quiet SHA256SUMS)

work=$(mktemp -d "${TMPDIR:-/tmp}/d13-complement-gcd.XXXXXXXX")
trap 'rm -rf -- "$work"' EXIT
if (( $# == 5 )); then
  sector=$(realpath -- "$3")
  allocation=$(realpath -- "$4")
  route=$(realpath -- "$5")
  printf '%s  %s\n' 518f226e4d5d9b824f4f3bee6dd4b8ea048987e5a881f3e37f498cfe7e6d903a \
    "$sector/CandidateSector.olean" \
    f0d66684d4f01b0986ae31529ef0ac7b3b27de4cf317ef6bf1f480f9097cdca7 \
    "$allocation/StockAllocation.olean" | sha256sum --check --quiet
fi
python3 -B "$src/prepare.py" "$1" "$2" "$work"
cp "$src"/*.lean "$work"
cd "$work"
export LEAN_PATH="$work"
opts=(-j 1 -M 1300 -DwarningAsError=true)
for m in StockData AnchorData GcdAllocation NativeGcdAllocation; do
  "$leanbin" "${opts[@]}" -o "$m.olean" "$m.lean"
done
"$leanbin" "${opts[@]}" Audit.lean | tee audit.txt
if (( $# == 5 )); then
  export LEAN_PATH="$work:$sector:$allocation:$route"
  "$leanbin" "${opts[@]}" -o AttachGcdStock.olean AttachGcdStock.lean
  "$leanbin" "${opts[@]}" AuditAttach.lean | tee -a audit.txt
fi
python3 - "$#" <<'PY'
from pathlib import Path
import re
import sys

allowed = {"propext", "Classical.choice", "Quot.sound"}
sources = ["Audit.lean"] + (["AuditAttach.lean"] if sys.argv[1] == "5" else [])
names = [line.split()[-1] for src in sources for line in Path(src).read_text().splitlines()
         if line.startswith("#print axioms ")]
lines = Path("audit.txt").read_text().splitlines()
assert len(lines) == len(names), lines
for line,name in zip(lines,names):
    match = re.fullmatch(r"'([^']+)' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)", line)
    assert match is not None and match[1] == name, line
    assert not match[2] or set(match[2].split(", ")) <= allowed, line
print(f"Lean 4.28.0 verified {len(names)} declaration axiom checks")
PY
