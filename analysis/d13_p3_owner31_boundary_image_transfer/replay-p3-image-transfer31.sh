#!/usr/bin/env bash
set -euo pipefail
if [[ "$#" -lt 2 || "$#" -gt 3 ]]; then
  printf 'usage: bash replay-p3-image-transfer31.sh ORDER_CAPS_ZIP HANDOFF_JSON [LEAN_BIN]\n' >&2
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
(cd -- "$here" && sha256sum -c P3-IMAGE-TRANSFER31.SHA256)
build=$(mktemp -d)
trap 'rm -rf -- "$build"' EXIT
printf '%s\n' "$version"
(
  cd -- "$here"
  export LEAN_PATH=$build
  for module in MixedThreshold JointLift StockCapacity SingletonMask CanonicalLift StockImage; do
    "$lean_bin" -o "$build/$module.olean" "$module.lean"
  done
  "$lean_bin" ImageTransfer.lean
)
python3 -EB "$here/check_p3_image_transfer31.py" "$1" "$2" "$here/MULTIPRIME.receipt.json" \
  "$here/P3-29TRIPLE.receipt.json" "$here/P3-29TAG1-TAIL.receipt.json" \
  "$here/P3-OWNER35-FLOOR.receipt.json" "$here/P3-ORDER17.receipt.json" \
  "$here/P3-SINGLETON33.receipt.json" "$here/P3-PAIR33.receipt.json" \
  "$here/P3-TRIPLE33.receipt.json" "$here/P3-MIXED-FLOOR.receipt.json" \
  "$here/P3-CAPACITY30.receipt.json" "$here/P3-IMAGE31.receipt.json" |
  cmp "$here/P3-IMAGE-TRANSFER31.receipt.json" -
printf 'Both reverse-window transfers and the inherited stock unit replayed.\n'
