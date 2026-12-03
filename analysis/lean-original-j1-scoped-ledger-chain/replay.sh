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
python3 -I -B extract_j1_ledger.py | cmp J1Published.lean -
j1_build=$(mktemp -d)
trap 'rm -rf -- "$j1_build"' EXIT
export LEAN_PATH=$j1_build
"$lean_bin" -o "$j1_build/CertificateLedger.olean" CertificateLedger.lean
"$lean_bin" -o "$j1_build/J1Published.olean" J1Published.lean
"$lean_bin" J1Chain.lean
