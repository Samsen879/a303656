#!/usr/bin/env bash
set -euo pipefail
if [ "$#" -ne 2 ]; then
  printf 'usage: bash replay-final-high-s.sh ORDER_CAPS_ZIP HANDOFF_JSON\n' >&2
  exit 2
fi
here=$(cd -- "$(dirname -- "$0")" && pwd)
(cd -- "$here" && sha256sum -c HIGH-S-FINAL.SHA256)
python3 -EB "$here/audit_owner29_tag1.py" "$1" "$2" "$here/OWNER30-TAG1.receipt.json" |
  cmp "$here/OWNER29-TAG1.receipt.json" -
printf 'The complete owner 29, tag 1 receipt replayed exactly.\n'
python3 -EB "$here/verify_high_s_coverage.py" "$1" "$2" "$here" |
  cmp "$here/HIGH-S-COVERAGE.receipt.json" -
printf 'The twelve-sector conditional coverage transition replayed exactly.\n'
