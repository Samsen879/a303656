#!/usr/bin/env bash
set -euo pipefail
if [ "$#" -ne 2 ]; then
  printf '%s\n' 'Usage: bash replay.sh kernel.zip adapter.zip' >&2
  exit 2
fi
kernel="$(realpath -- "$1")"
adapter="$(realpath -- "$2")"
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
cp RemainingCharts3563.lean DEPENDENCIES.sha256 lean-toolchain LEAN_OUTPUT.txt "$tmp/"
copy_inputs() {
  local source="$1"
  shift
  local filename
  for filename; do
    if [ -d "$source" ]; then
      cp -- "$source/$filename" "$tmp/$filename"
    else
      unzip -p "$source" "$filename" > "$tmp/$filename"
    fi
  done
}
copy_inputs "$kernel" SyncResidues.lean Chart3563.lean
copy_inputs "$adapter" ChartAdapter.lean EvenChart3563.lean
cd "$tmp"
sha256sum -c DEPENDENCIES.sha256
export LEAN_PATH="$tmp"
for module in SyncResidues Chart3563 ChartAdapter EvenChart3563; do
  "$lean" -o "$module.olean" "$module.lean" >> dependency-axioms.log
done
"$lean" RemainingCharts3563.lean | tee replay.log
cmp LEAN_OUTPUT.txt replay.log
printf '%s\n' 'Cold replay passed for all four chart cores.'
