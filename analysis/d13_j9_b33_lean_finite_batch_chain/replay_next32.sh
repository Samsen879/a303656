#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -ne 1 ]; then
  printf 'Usage: bash replay_next32.sh PATH_TO_PINNED_PUBLIC_INPUTS\n' >&2
  exit 2
fi
inputs=$(cd -- "$1" && pwd)
here=$(cd -- "$(dirname -- "$0")" && pwd)
lean_bin=$(command -v "${LEAN:-lean}")
case "$lean_bin" in
  /*) ;;
  *) lean_bin="$PWD/$lean_bin" ;;
esac
cd -- "$here"
sha256sum --quiet -c NEXT32.sha256
sha256sum --quiet -c ROUND24.sha256
sha256sum --quiet -c SHA256SUMS

version=$("$lean_bin" --version)
printf '%s\n' "$version"
case "$version" in
  *"version 4.28.0,"*"commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b,"*) ;;
  *) printf 'Expected the Lean 4.28.0 release.\n' >&2; exit 1 ;;
esac

build=$(mktemp -d)
trap 'rm -rf -- "$build"' EXIT
python3 -IB export_projection.py > "$build/ProjectionData.lean"
cmp -- ProjectionData.lean "$build/ProjectionData.lean"
python3 -IB export_batch.py > "$build/BatchData.lean"
cmp -- BatchData.lean "$build/BatchData.lean"
python3 -EsB export_round24.py > "$build/RoundData.lean"
cmp -- RoundData.lean "$build/RoundData.lean"

python3 -EsB export_next32.py "$inputs" > "$build/Next32Data.lean"
(cd -- "$build" && sha256sum --quiet -c "$here/GENERATED32.sha256")

mkdir "$build/mutant"
cp -- "$inputs"/{SHA256SUMS,plan.json,fold.json,omit.json,controls.json,tile-[0-9][0-9].json} "$build/mutant/"
python3 -IB - "$build/mutant/tile-00.json" <<'PY'
from json import loads
from pathlib import Path
import sys

path = Path(sys.argv[1])
raw = path.read_bytes()
tile = loads(raw)
assert (tile["x_mod17"], tile["indices"]) == (3, [201326592, 268435456])
residue = tile["primary"]["product_hex"]
shifted = format(int(residue, 16) + 1, "x")
path.write_bytes(raw.replace(f'"{residue}"'.encode(), f'"{shifted}"'.encode(), 1))
PY
if python3 -EsB export_next32.py "$build/mutant" > "$build/mutant.log" 2>&1; then
  printf 'Changed tile 00 unexpectedly passed the byte check.\n' >&2
  exit 1
fi
grep -q 'tile-00.json fails #3001 byte pin' "$build/mutant.log"
printf 'Changed lane-3 tile 00 rejected by its published byte pin.\n'

for f in ./*.lean; do
  case "$f" in
    ./Next32Data.lean) ;;
    *) cp -- "$f" "$build/" ;;
  esac
done
cp -- lean-toolchain "$build/"
cd -- "$build"
export LEAN_PATH="$build"
for module in IntervalChain ModularFold ProgressionExclusion PrimeSupport OrderBridge Fermat D13J9 ProjectionArithmetic ProjectionData SignedProjection Lanes PartialBatch BatchData Batch BatchJoin RoundData Round24 BatchChain Next32Data; do
  "$lean_bin" -j 1 -M 1300 -DwarningAsError=true -o "$module.olean" "$module.lean" >> prior.log
done
"$lean_bin" -j 1 -M 1300 -DwarningAsError=true Next32.lean | tee axioms.log

awk '
  /does not depend on any axioms$/ { audited++ }
  /depends on axioms: / {
    audited++
    sub(/^.*depends on axioms: \[/, "")
    sub(/\]$/, "")
    n = split($0, names, ", ")
    for (i = 1; i <= n; i++)
      if (names[i] != "propext" && names[i] != "Classical.choice" && names[i] != "Quot.sound")
        bad = 1
  }
  END {
    if (bad || audited != 23) exit 1
    printf "Cold replay passed. Audited %d new declarations.\n", audited
  }
' axioms.log
