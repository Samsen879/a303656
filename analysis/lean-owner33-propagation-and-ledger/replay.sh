#!/usr/bin/env bash
set -euo pipefail
if [[ $# -gt 1 ]]; then
  printf '%s\n' 'Usage: bash replay.sh [LEAN_BIN]' >&2
  exit 2
fi
here=$(cd -- "$(dirname -- "$0")" && pwd)
lean_bin=${1:-lean}

case "$lean_bin" in
  /*) ;;
  */*) lean_bin=$PWD/$lean_bin ;;
esac
version=$("$lean_bin" --version)
[[ "$version" == "Lean (version 4.28.0,"* ]]
printf '%s\n' "$version"
cd "$here"
sha256sum -c SHA256SUMS
python3 -I -B extract_published.py PROOF-3285.md P3-OWNER33-LEDGER.receipt.json | cmp Owner33Published.lean -
owner33_build=$(mktemp -d)
trap 'rm -rf -- "$owner33_build"' EXIT
export LEAN_PATH=$owner33_build
"$lean_bin" -o "$owner33_build/PrimeFloorCaps.olean" PrimeFloorCaps.lean
"$lean_bin" -o "$owner33_build/Owner33Published.olean" Owner33Published.lean
"$lean_bin" Owner33Propagation.lean
