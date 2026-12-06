#!/usr/bin/env bash
set -euo pipefail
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
cp deps/*.lean ./*.lean lean-toolchain LEAN_OUTPUT.txt "$tmp/"
cd "$tmp"
export LEAN_PATH="$tmp"
deps=(
  SyncResidues Chart3563 ChartAdapter EvenChart3563 RemainingCharts3563
  PellReduction3558 PellPhases3558 HighBridge3558
  LowSlices3560 LowSquareClasses FiniteLehmer3560
  OrientedNorm14 D14TwoAdic EvenB2Closure3560
  OrientedNorm46 DyadicQuadratic EvenA2Closure3560
)
for m in "${deps[@]}"; do
  "$lean" -o "$m.olean" "$m.lean" >> dependency-axioms.log
done
{
  "$lean" -o OrientedGaussian5.olean OrientedGaussian5.lean
  "$lean" -o GaussianUnit5.olean GaussianUnit5.lean
  "$lean" -o A3Closure3560.olean A3Closure3560.lean
  "$lean" SplitLabels3563.lean
} | tee replay.log
cmp LEAN_OUTPUT.txt replay.log
printf '%s\n' 'Cold replay passed for the complete split-label classification above 32.'
