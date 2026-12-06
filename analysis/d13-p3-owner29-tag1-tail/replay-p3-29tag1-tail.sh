#!/usr/bin/env bash
set -euo pipefail
if [ "$#" -ne 2 ]; then
  printf 'usage: bash replay-p3-29tag1-tail.sh ORDER_CAPS_ZIP HANDOFF_JSON\n' >&2
  exit 2
fi
here=$(cd -- "$(dirname -- "$0")" && pwd)
(cd -- "$here" && sha256sum -c P3-29TAG1-TAIL.SHA256)
python3 -EB "$here/check_p3_29tag1_tail.py" "$1" "$2" \
  "$here/MULTIPRIME.receipt.json" "$here/P3-29TRIPLE.receipt.json" \
  "$here/P3-FLOOR-TRANSFER.receipt.json" |
  cmp "$here/P3-29TAG1-TAIL.receipt.json" -
printf 'The remaining signed owner-29 triple tail replayed exactly.\n'
