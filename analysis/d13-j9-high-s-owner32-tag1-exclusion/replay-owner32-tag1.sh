#!/usr/bin/env bash
set -euo pipefail
if [ "$#" -ne 2 ]; then
  printf 'usage: bash replay-owner32-tag1.sh ORDER_CAPS_ZIP HANDOFF_JSON\n' >&2
  exit 2
fi
here=$(cd -- "$(dirname -- "$0")" && pwd)
(cd -- "$here" && sha256sum -c OWNER32-TAG1.SHA256)
python3 -EB "$here/audit_owner32_tag1.py" "$1" "$2" "$here/OWNER33-TAG17.receipt.json" |
  cmp "$here/OWNER32-TAG1.receipt.json" -
printf 'The complete owner 32, tag 1 receipt replayed exactly.\n'
