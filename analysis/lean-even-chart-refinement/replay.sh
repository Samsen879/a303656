#!/usr/bin/env bash
set -euo pipefail
if [ "$#" -ne 1 ]; then
  printf '%s\n' 'Usage: bash replay.sh /path/to/3568-source.zip-or-directory' >&2
  exit 2
fi
deps="$(realpath -- "$1")"
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
lean="$(command -v "${LEAN_BIN:-lean}")"
case "$lean" in /*) ;; *) lean="$PWD/$lean" ;; esac
version="$(cat lean-toolchain)"
version="${version##*:v}"
reported="$("$lean" --version)"
printf '%s\n' "$reported"
case "$reported" in
  "Lean (version $version, "*) ;;
  *) printf '%s\n' "Expected Lean $version" >&2; exit 1 ;;
esac
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
cp ChartAdapter.lean EvenChart3563.lean DEPENDENCIES.sha256 lean-toolchain LEAN_OUTPUT.txt "$tmp/"
for f in SyncResidues.lean Chart3563.lean; do
  if [ -d "$deps" ]; then
    cp -- "$deps/$f" "$tmp/$f"
  else
    unzip -p "$deps" "$f" > "$tmp/$f"
  fi
done
cd "$tmp"
sha256sum -c DEPENDENCIES.sha256
export LEAN_PATH="$tmp"
"$lean" -o SyncResidues.olean SyncResidues.lean > dependency-axioms.log
"$lean" -o Chart3563.olean Chart3563.lean >> dependency-axioms.log
{
  "$lean" -o ChartAdapter.olean ChartAdapter.lean
  "$lean" EvenChart3563.lean
} | tee replay.log
cmp LEAN_OUTPUT.txt replay.log
printf '%s\n' 'Cold replay passed.'
