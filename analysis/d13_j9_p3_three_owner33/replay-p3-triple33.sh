#!/usr/bin/env bash
set -euo pipefail
if [[ "$#" -lt 2 || "$#" -gt 3 ]]; then
  printf 'usage: bash replay-p3-triple33.sh ORDER_CAPS_ZIP HANDOFF_JSON [LEAN_BIN]\n' >&2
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
if [[ "$version" != "Lean (version 4.28.0,"* ]]; then
  printf 'expected Lean 4.28.0, got %s\n' "$version" >&2
  exit 2
fi
(cd -- "$here" && sha256sum -c P3-TRIPLE33.SHA256)
set -- "$1" "$2" "$here/MULTIPRIME.receipt.json" "$here/P3-29TRIPLE.receipt.json" \
  "$here/P3-29TAG1-TAIL.receipt.json" "$here/P3-OWNER35-FLOOR.receipt.json" \
  "$here/P3-ORDER17.receipt.json" "$here/P3-SINGLETON33.receipt.json" \
  "$here/P3-PAIR33.receipt.json"
python3 -EB "$here/check_p3_triple33.py" --lean-values "$@" | cmp "$here/NativeTripleData.lean" -
build=$(mktemp -d)
trap 'rm -rf -- "$build"' EXIT
printf '%s\n' "$version"
(
  cd -- "$here"
  export LEAN_PATH=$build
  "$lean_bin" -o "$build/OrderedTrace.olean" OrderedTrace.lean
  "$lean_bin" -o "$build/SingletonMask.olean" SingletonMask.lean
  "$lean_bin" -o "$build/TripleMask.olean" TripleMask.lean
  "$lean_bin" -o "$build/NativeTripleData.olean" NativeTripleData.lean
  "$lean_bin" NativeTripleChecks.lean
)
python3 -EB "$here/check_p3_triple33.py" "$@" | cmp "$here/P3-TRIPLE33.receipt.json" -
printf 'The two native owner-33 triple masks and stock product replayed exactly.\n'
