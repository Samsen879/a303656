#!/usr/bin/env bash
set -euo pipefail
project="$(cd "$(dirname "$0")" && pwd)"
uniform="$(realpath "${1:-$project/../A303656LeanUniformOddDepth.zip}")"
nested="$(realpath "${2:-$project/../A303656LeanNestedSplit3557.zip}")"
classification="$(realpath "${3:-$project/../A303656LeanSplitLabels3563.zip}")"
menu="$(realpath "${4:-$project/../A303656LeanFiniteMenu.zip}")"
sparse="$(realpath "${5:-$project/../A303656LeanSparseRejection.zip}")"
norm="$(realpath "${6:-$project/../A303656LeanOddInertNorm3557.zip}")"
freshness="$(realpath "${7:-$project/../A303656LeanInertPrimeFreshness3557.zip}")"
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
stage_dependency "$uniform" "$tmp/uniform" 9aec7bb2a825da47e35a723c0154a3b092c0bed37103d3b552e964594a48d86a
stage_dependency "$nested" "$tmp/nested" 9d7b55a7a7b2b25346da8cac4b025a7f6ade2494e4552c3d668911fe8466642e
stage_dependency "$classification" "$tmp/classification" 2c658747a83af239fd46a7c21db658fbe16a8c173d82830c5f334494b9057d4f
stage_dependency "$menu" "$tmp/menu" 38c9a9058ff1e0f5a0a4706f13f2667c25ef82e317da0ea6163e40583486772e
stage_dependency "$sparse" "$tmp/sparse" 96127bd423c0aa4dde7062994a61045a0ecdd35296165fb261218d38e4b257bd
stage_dependency "$norm" "$tmp/norm" 312004ce117b36c3549981ce3fec7927c6866d2d0f853337d7187906fdcc1ceb
stage_dependency "$freshness" "$tmp/freshness" cd42bb123d6f38e1dcd640947bf062808920e073617b8c9f9feed87441248d4f
for source in uniform nested classification menu sparse norm freshness; do
  (cd "$tmp/$source" && sha256sum --quiet -c SHA256SUMS)
done
cp "$tmp"/classification/{deps/,}*.lean "$tmp"/freshness/prior/{SplitReflection3557,FreshnessLock3557}.lean \
  "$tmp"/freshness/{InertPrime3557,FreshWitness3557,FullStateReturn3557}.lean \
  "$tmp"/nested/{NestedSplit3557,PellBinary3557}.lean \
  "$tmp"/norm/{InertNonresidue,OddInertNorm}.lean "$tmp"/norm/prior/InertSquareDescent.lean \
  "$tmp"/uniform/{UniformOddDepth,CongruenceJoin,UniformLockJoin}.lean \
  "$tmp"/menu/A303656Menu.lean "$tmp"/sparse/A303656Sparse.lean \
  ./*.lean LEAN_OUTPUT.txt lean-toolchain "$tmp/"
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
  NestedSplit3557 PellBinary3557 InertSquareDescent InertNonresidue OddInertNorm
  UniformOddDepth CongruenceJoin UniformLockJoin A303656Menu A303656Sparse
)
for m in "${deps[@]}"; do
  if ! "$lean" -o "$m.olean" "$m.lean" >> dependency-axioms.log 2>&1; then
    cat dependency-axioms.log >&2
    exit 1
  fi
done
{
  "$lean" -o PellPeriodLocks.olean PellPeriodLocks.lean
  "$lean" -o DoubleClock3634.olean DoubleClock3634.lean
  "$lean" Added27_3634.lean
} | tee replay.log
cmp LEAN_OUTPUT.txt replay.log
printf '%s\n' 'Cold replay passed for the fixed #3634 native return and added-27 phase control.'
