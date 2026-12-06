#!/usr/bin/env bash
set -euo pipefail
if [[ $# -lt 2 || $# -gt 3 ]]; then
  printf '%s\n' 'Usage: bash replay-p3-image-endpoint31.sh ORDER_CAPS_ZIP SIGNED_HANDOFF_JSON [LEAN_BIN]' >&2
  exit 2
fi
here=$(cd -- "$(dirname -- "$0")" && pwd)
lean_bin=${3:-lean}

case "$lean_bin" in
  /*) ;;
  */*) lean_bin=$PWD/$lean_bin ;;
esac
version=$("$lean_bin" --version)
[[ "$version" == "Lean (version 4.28.0,"* ]]
(cd -- "$here" && sha256sum -c P3-IMAGE-TRANSFER31.SHA256 && sha256sum -c P3-IMAGE-ENDPOINT31.SHA256)
build=$(mktemp -d)
trap 'rm -rf -- "$build"' EXIT
python3 -EB "$here/check_p3_image_endpoint31.py" "$1" "$2" --lean-data "$build/NativeEndpoint31Data.lean" |
  cmp "$here/P3-IMAGE-ENDPOINT31.receipt.json" -
printf '%s\n' "$version"
(
  cd -- "$here"
  export LEAN_PATH=$build
  for module in MixedThreshold JointLift StockCapacity SingletonMask CanonicalLift StockImage; do
    "$lean_bin" -o "$build/$module.olean" "$module.lean"
  done
  (cd -- "$build" && "$lean_bin" -o NativeEndpoint31Data.olean NativeEndpoint31Data.lean)
  "$lean_bin" ImageEndpoint31.lean
)
printf '%s\n' 'Exact owner-31 endpoint extension, gcd, and omission control replayed.'
