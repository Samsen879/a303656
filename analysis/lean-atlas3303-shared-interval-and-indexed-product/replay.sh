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
atlas_build=$(mktemp -d)
trap 'rm -rf -- "$atlas_build"' EXIT
python3 -I -B extract_atlas_rows.py atlas3303.json | cmp AtlasRows3303.lean -
export LEAN_PATH=$atlas_build
for name in ClippedCRT PartnerWindow IndexedProduct AtlasRows3303; do
  "$lean_bin" -o "$atlas_build/$name.olean" "$name.lean"
done
"$lean_bin" Atlas3303.lean
