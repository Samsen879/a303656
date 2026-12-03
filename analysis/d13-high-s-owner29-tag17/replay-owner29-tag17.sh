#!/usr/bin/env bash
set -euo pipefail
if [ "$#" -ne 2 ]; then
  printf 'usage: bash replay-owner29-tag17.sh ORDER_CAPS_ZIP HANDOFF_JSON\n' >&2
  exit 2
fi
here=$(cd -- "$(dirname -- "$0")" && pwd)
(cd -- "$here" && sha256sum -c OWNER29-TAG17.SHA256)
python3 -EB "$here/audit_owner29_tag17.py" "$1" "$2" "$here/OWNER30-TAG17.receipt.json" |
  cmp "$here/OWNER29-TAG17.receipt.json" -
printf 'The complete owner 29, tag 17 receipt replayed exactly.\n'
