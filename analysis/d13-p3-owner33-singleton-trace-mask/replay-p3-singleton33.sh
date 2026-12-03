#!/usr/bin/env bash
set -euo pipefail
if [[ "$#" -lt 2 || "$#" -gt 3 ]]; then
  printf 'usage: bash replay-p3-singleton33.sh ORDER_CAPS_ZIP HANDOFF_JSON [LEAN_BIN]\n' >&2
  exit 2
fi
here=$(cd -- "$(dirname -- "$0")" && pwd)
lean_bin=lean
if [[ "$#" -eq 3 ]]; then
  lean_bin=$3
fi
version=$("$lean_bin" --version)
if [[ "$version" != "Lean (version 4.28.0,"* ]]; then
  printf 'expected Lean 4.28.0, got %s\n' "$version" >&2
  exit 2
fi
(cd -- "$here" && sha256sum -c P3-SINGLETON33.SHA256)
printf '%s\n' "$version"
"$lean_bin" "$here/SingletonMask.lean"
python3 -EB "$here/check_p3_singleton33.py" "$1" "$2" \
  "$here/MULTIPRIME.receipt.json" "$here/P3-29TRIPLE.receipt.json" \
  "$here/P3-29TAG1-TAIL.receipt.json" "$here/P3-OWNER35-FLOOR.receipt.json" \
  "$here/P3-ORDER17.receipt.json" |
  cmp "$here/P3-SINGLETON33.receipt.json" -
printf 'Both signed owner-33 singleton products replayed exactly.\n'
