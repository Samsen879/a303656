#!/usr/bin/env bash
set -euo pipefail
if [ "$#" -ne 0 ] && [ "$#" -ne 3 ]; then
  printf '%s\n' 'Usage: bash replay.sh [kernel.zip adapter.zip remaining-charts.zip]' >&2
  exit 2
fi
if [ "$#" -eq 3 ]; then
  kernel="$(realpath -- "$1")"
  adapter="$(realpath -- "$2")"
  remaining="$(realpath -- "$3")"
fi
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
cp PellReduction3558.lean PellPhases3558.lean HighBridge3558.lean DEPENDENCIES.sha256 \
  lean-toolchain LEAN_CORE_OUTPUT.txt LEAN_HIGH_OUTPUT.txt "$tmp/"
cd "$tmp"
export LEAN_PATH="$tmp"
{
  "$lean" -o PellReduction3558.olean PellReduction3558.lean
  "$lean" -o PellPhases3558.olean PellPhases3558.lean
} | tee core.log
cmp LEAN_CORE_OUTPUT.txt core.log
if [ "$#" -eq 0 ]; then
  printf '%s\n' 'Cold square-to-Pell and phase replay passed.'
  exit 0
fi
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
copy_inputs "$remaining" RemainingCharts3563.lean
sha256sum -c DEPENDENCIES.sha256
for module in SyncResidues Chart3563 ChartAdapter EvenChart3563 RemainingCharts3563; do
  "$lean" -o "$module.olean" "$module.lean" >> dependency-axioms.log
done
"$lean" HighBridge3558.lean | tee high.log
cmp LEAN_HIGH_OUTPUT.txt high.log
printf '%s\n' 'Cold replay passed for the original high-exponent square exclusion.'
