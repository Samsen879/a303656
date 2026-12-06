#!/usr/bin/env bash
set -euo pipefail
if [ "$#" -ne 2 ]; then
  printf 'usage: bash replay-p3-owner35-floor.sh ORDER_CAPS_ZIP HANDOFF_JSON\n' >&2
  exit 2
fi
here=$(cd -- "$(dirname -- "$0")" && pwd)
(cd -- "$here" && sha256sum -c P3-OWNER35-FLOOR.SHA256)
python3 -EB "$here/check_p3_owner35_floor.py" "$1" "$2" \
  "$here/MULTIPRIME.receipt.json" "$here/P3-29TRIPLE.receipt.json" \
  "$here/P3-29TAG1-TAIL.receipt.json" |
  cmp "$here/P3-OWNER35-FLOOR.receipt.json" -
printf 'The owner-35 floor and signed p3-only transfer replayed exactly.\n'
