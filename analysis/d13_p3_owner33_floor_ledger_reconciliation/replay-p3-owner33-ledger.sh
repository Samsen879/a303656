#!/usr/bin/env bash
set -euo pipefail
if [[ $# -lt 2 || $# -gt 3 ]]; then
  printf '%s\n' 'Usage: bash replay-p3-owner33-ledger.sh ORDER_CAPS_ZIP SIGNED_HANDOFF_JSON [LEAN_BIN]' >&2
  exit 2
fi
here=$(cd -- "$(dirname -- "$0")" && pwd)
lean_bin=${3:-lean}

version=$("$lean_bin" --version)
[[ "$version" == "Lean (version 4.28.0,"* ]]
(cd -- "$here" && sha256sum -c P3-IMAGE-TRANSFER31.SHA256 && sha256sum -c P3-OWNER33-LEDGER.SHA256)
printf '%s\n' "$version"
"$lean_bin" "$here/P3Owner33Ledger.lean"
python3 -EB "$here/check_p3_owner33_ledger.py" "$1" "$2" | cmp "$here/P3-OWNER33-LEDGER.receipt.json" -
printf '%s\n' 'Exact original ledger, 11 inherited stages and owner-33 partition replayed.'
