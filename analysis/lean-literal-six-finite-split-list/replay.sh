#!/usr/bin/env bash
set -euo pipefail
project="$(cd "$(dirname "$0")" && pwd)"
norm="$(realpath "${1:-$project/../A303656LeanOddInertNorm3557.zip}")"
nested="$(realpath "${2:-$project/../A303656LeanNestedSplit3557.zip}")"
classification="$(realpath "${3:-$project/../A303656LeanSplitLabels3563.zip}")"
freshness="$(realpath "${4:-$project/../A303656LeanInertPrimeFreshness3557.zip}")"
lean="$(command -v "${LEAN_BIN:-lean}")"
case "$lean" in /*) ;; *) lean="$PWD/$lean" ;; esac
cd "$project"
sha256sum -c SHA256SUMS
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
stage_dependency() {
  local input="$1" target="$2" digest="$3"
  if [[ -d "$input" ]]; then
    mkdir "$target"
    cp -a "$input/." "$target/"
  else
    printf '%s  %s\n' "$digest" "$input" | sha256sum -c -
    unzip -q "$input" -d "$target"
  fi
}
stage_dependency "$norm" "$tmp/norm" 312004ce117b36c3549981ce3fec7927c6866d2d0f853337d7187906fdcc1ceb
stage_dependency "$nested" "$tmp/nested" 9d7b55a7a7b2b25346da8cac4b025a7f6ade2494e4552c3d668911fe8466642e
stage_dependency "$classification" "$tmp/classification" 2c658747a83af239fd46a7c21db658fbe16a8c173d82830c5f334494b9057d4f
stage_dependency "$freshness" "$tmp/freshness" cd42bb123d6f38e1dcd640947bf062808920e073617b8c9f9feed87441248d4f
for source in norm nested classification freshness; do
  printf '%s\n' "Checking $source source manifest"
  (cd "$tmp/$source" && sha256sum --quiet -c SHA256SUMS)
done
cp "$tmp"/classification/{deps/,}*.lean "$tmp"/freshness/prior/{SplitReflection3557,FreshnessLock3557}.lean \
  "$tmp"/freshness/{InertPrime3557,FreshWitness3557,FullStateReturn3557}.lean \
  "$tmp"/nested/*.lean "$tmp"/norm/{prior/,}*.lean ./*.lean LEAN_OUTPUT.txt lean-toolchain "$tmp/"
cd "$tmp"
export LEAN_PATH="$tmp"
deps=(
  SyncResidues Chart3563 ChartAdapter EvenChart3563 RemainingCharts3563
  PellReduction3558 PellPhases3558 HighBridge3558
  LowSlices3560 LowSquareClasses FiniteLehmer3560
  OrientedNorm14 D14TwoAdic EvenB2Closure3560
  OrientedNorm46 DyadicQuadratic EvenA2Closure3560
  OrientedGaussian5 GaussianUnit5 A3Closure3560 SplitLabels3563
  SplitReflection3557 FreshnessLock3557 InertPrime3557 FreshWitness3557 FullStateReturn3557
  NestedSplit3557 PellBinary3557 NativeSplit3557
  InertSquareDescent InertNonresidue OddInertNorm SplitNoTwoSquares3557
)
for m in "${deps[@]}"; do
  if ! "$lean" -o "$m.olean" "$m.lean" >> dependency-axioms.log 2>&1; then
    cat dependency-axioms.log >&2
    exit 1
  fi
done
{
  "$lean" LiteralSix3557.lean
  "$lean" FiniteSplit3557.lean
} | tee replay.log
cmp LEAN_OUTPUT.txt replay.log
printf '%s\n' 'Cold replay passed for the literal archived six and the finite split-list lift.'
