#!/usr/bin/env bash
set -euo pipefail
if [ "$#" -ne 2 ]; then
  printf 'usage: bash replay-p3-29triple.sh ORDER_CAPS_ZIP HANDOFF_JSON\n' >&2
  exit 2
fi
here=$(cd -- "$(dirname -- "$0")" && pwd)
(cd -- "$here" && sha256sum -c P3-29TRIPLE.SHA256)
python3 -EB "$here/check_p3_29triple.py" "$1" "$2" "$here/MULTIPRIME.receipt.json" |
  cmp "$here/P3-29TRIPLE.receipt.json" -
printf 'The full signed owner-29 triple obstruction replayed exactly.\n'
