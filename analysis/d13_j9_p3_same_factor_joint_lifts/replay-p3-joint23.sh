#!/usr/bin/env bash
set -euo pipefail
if [[ "$#" -lt 2 || "$#" -gt 3 ]]; then
  printf 'usage: bash replay-p3-joint23.sh ORDER_CAPS_ZIP HANDOFF_JSON [LEAN_BIN]\n' >&2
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
(cd -- "$here" && sha256sum -c P3-JOINT23.SHA256)
build=$(mktemp -d)
trap 'rm -rf -- "$build"' EXIT
printf '%s\n' "$version"
(
  cd -- "$here"
  export LEAN_PATH=$build
  "$lean_bin" -o "$build/MixedThreshold.olean" MixedThreshold.lean
  "$lean_bin" JointLift.lean
)
python3 -EB "$here/check_p3_joint23.py" "$1" "$2" "$here/P3-29TRIPLE.receipt.json" \
  "$here/P3-29TAG1-TAIL.receipt.json" "$here/P3-SINGLETON33.receipt.json" \
  "$here/P3-PAIR33.receipt.json" "$here/P3-TRIPLE33.receipt.json" \
  "$here/P3-MIXED-FLOOR.receipt.json" | cmp "$here/P3-JOINT23.receipt.json" -
printf 'The same-factor joint residue table and conditional signed lifts replayed exactly.\n'
