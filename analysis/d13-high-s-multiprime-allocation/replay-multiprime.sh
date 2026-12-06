#!/usr/bin/env bash
set -euo pipefail
if [ "$#" -ne 2 ]; then
  printf 'usage: bash replay-multiprime.sh ORDER_CAPS_ZIP HANDOFF_JSON\n' >&2
  exit 2
fi
here=$(cd -- "$(dirname -- "$0")" && pwd)
(cd -- "$here" && sha256sum -c MULTIPRIME.SHA256)
python3 -EB "$here/check_multiprime_allocation.py" "$1" "$2" "$here/HIGH-S-COVERAGE.receipt.json" |
  cmp "$here/MULTIPRIME.receipt.json" -
printf 'The exact bounded allocation inventory and native controls replayed exactly.\n'
