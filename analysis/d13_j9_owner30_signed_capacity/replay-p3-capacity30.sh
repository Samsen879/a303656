#!/usr/bin/env bash
set -euo pipefail
if [[ "$#" -lt 2 || "$#" -gt 3 ]]; then
  printf 'usage: bash replay-p3-capacity30.sh ORDER_CAPS_ZIP HANDOFF_JSON [LEAN_BIN]\n' >&2
  exit 2
fi
here=$(cd -- "$(dirname -- "$0")" && pwd)
lean_bin=lean
if [[ "$#" -eq 3 ]]; then
  lean_bin=$3
fi
case "$lean_bin" in
  /*) ;;
  */*) lean_bin=$PWD/$lean_bin ;;
esac
version=$("$lean_bin" --version)
[[ "$version" == "Lean (version 4.28.0,"* ]] || { printf 'unexpected Lean version %s\n' "$version" >&2; exit 2; }
(cd -- "$here" && sha256sum -c P3-CAPACITY30.SHA256)
set -- "$1" "$2" "$here/MULTIPRIME.receipt.json" "$here/P3-29TRIPLE.receipt.json" \
  "$here/P3-29TAG1-TAIL.receipt.json" "$here/P3-OWNER35-FLOOR.receipt.json" \
  "$here/P3-ORDER17.receipt.json" "$here/P3-SINGLETON33.receipt.json" \
  "$here/P3-PAIR33.receipt.json" "$here/P3-TRIPLE33.receipt.json" \
  "$here/P3-MIXED-FLOOR.receipt.json" "$here/P3-JOINT23.receipt.json"
python3 -EB "$here/check_p3_capacity30.py" --lean-values "$@" | cmp "$here/NativeCapacityData.lean" -
build=$(mktemp -d)
trap 'rm -rf -- "$build"' EXIT
printf '%s\n' "$version"
(
  cd -- "$here"
  export LEAN_PATH=$build
  for module in OrderedTrace SingletonMask TripleMask MixedThreshold JointLift StockCapacity NativeCapacityData; do
    "$lean_bin" -o "$build/$module.olean" "$module.lean"
  done
  "$lean_bin" NativeCapacityChecks.lean
)
python3 -EB "$here/check_p3_capacity30.py" "$@" | cmp "$here/P3-CAPACITY30.receipt.json" -
printf 'The signed owner-30 pair capacities and exact stock cover replayed.\n'
