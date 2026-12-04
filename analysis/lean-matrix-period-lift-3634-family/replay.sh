#!/usr/bin/env bash
set -euo pipefail
project="$(cd "$(dirname "$0")" && pwd)"
if (( $# != 8 )); then
  printf '%s\n' 'usage: bash replay.sh UNIFORM NESTED CLASSIFICATION MENU SPARSE NORM FRESHNESS CLOCK' >&2
  exit 2
fi
depsources=()
for src in "$@"; do depsources+=("$(realpath "$src")"); done
lean="$(command -v "${LEAN_BIN:-lean}")"
case "$lean" in /*) ;; *) lean="$PWD/$lean" ;; esac
cd "$project"
sha256sum -c SHA256SUMS
member=(
  A303656LeanUniformOddDepth.zip
  A303656LeanNestedSplit3557.zip
  A303656LeanSplitLabels3563.zip
  A303656LeanFiniteMenu.zip
  A303656LeanSparseRejection.zip
  A303656LeanOddInertNorm3557.zip
  A303656LeanInertPrimeFreshness3557.zip
  A303656LeanDoubleClock3634.zip
)

version="$(cat lean-toolchain)"
version="${version##*:v}"
reported="$("$lean" --version)"
printf '%s\n' "$reported"
case "$reported" in
  "Lean (version $version, "*"commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b, Release)" ) ;;
  *) printf '%s\n' "Expected official Lean $version release" >&2; exit 1 ;;
esac
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
for i in "${!member[@]}"; do
  zip="${member[$i]}"
  src="${depsources[$i]}"
  unpack="$tmp/${zip%.zip}"
  if [[ -d "$src" ]]; then
    mkdir -p "$unpack"
    cp -a "$src/." "$unpack/"
  else
    expected="$(awk -v f="$zip" '$2==f {print $1}' "$project/DEPENDENCIES.sha256")"
    printf '%s  %s\n' "$expected" "$src" | sha256sum -c -
    unzip -q "$src" -d "$unpack"
  fi
  (cd "$unpack" && sha256sum --quiet -c SHA256SUMS)
done
uniform="$tmp/A303656LeanUniformOddDepth"
nested="$tmp/A303656LeanNestedSplit3557"
classification="$tmp/A303656LeanSplitLabels3563"
menu="$tmp/A303656LeanFiniteMenu"
sparse="$tmp/A303656LeanSparseRejection"
norm="$tmp/A303656LeanOddInertNorm3557"
freshness="$tmp/A303656LeanInertPrimeFreshness3557"
clock="$tmp/A303656LeanDoubleClock3634"
cp "$classification"/{deps/,}*.lean \
  "$freshness"/prior/{SplitReflection3557,FreshnessLock3557}.lean \
  "$freshness"/{InertPrime3557,FreshWitness3557,FullStateReturn3557}.lean \
  "$nested"/{NestedSplit3557,PellBinary3557}.lean \
  "$norm"/{InertNonresidue,OddInertNorm}.lean "$norm"/prior/InertSquareDescent.lean \
  "$uniform"/{UniformOddDepth,CongruenceJoin,UniformLockJoin}.lean \
  "$menu/A303656Menu.lean" "$sparse/A303656Sparse.lean" \
  "$clock"/{PellPeriodLocks,DoubleClock3634}.lean \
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
  PellPeriodLocks DoubleClock3634
)
for m in "${deps[@]}"; do
  if ! "$lean" -o "$m.olean" "$m.lean" >> dependency-axioms.log 2>&1; then
    cat dependency-axioms.log >&2
    exit 1
  fi
done
{
  "$lean" -o MatrixPowerLift.olean MatrixPowerLift.lean
  "$lean" -o PellPrimePower.olean PellPrimePower.lean
  "$lean" PrimePowerFamily3634.lean
} | tee replay.log
cmp LEAN_OUTPUT.txt replay.log
printf '%s\n' 'Cold replay passed for the generic lift and all-exponent #3634 progression.'
