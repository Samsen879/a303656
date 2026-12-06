#!/usr/bin/env bash
set -euo pipefail
if [ "$#" -ne 2 ]; then
  printf 'usage: bash replay-owner35.sh ORDER_CAPS_ZIP HANDOFF_JSON\n' >&2
  exit 2
fi
here=$(cd -- "$(dirname -- "$0")" && pwd)
(cd -- "$here" && sha256sum -c OWNER35.SHA256)
python3 -EB "$here/check_owner35.py" "$1" "$2" --cross-check | diff -u "$here/OWNER35.REPLAY.txt" -
