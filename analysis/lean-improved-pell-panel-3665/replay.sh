#!/usr/bin/env bash
set -euo pipefail
scalar=false
if [[ "${1:-}" == "--scalar" ]]; then
  scalar=true
  shift
fi
project="$(cd "$(dirname "$0")" && pwd)"
if "$scalar"; then expected_count=1; else expected_count=10; fi
if (( $# != expected_count )); then
  printf '%s\n' 'Usage: bash replay.sh ORDERBOX UNIFORM NESTED CLASSIFICATION MENU SPARSE NORM FRESHNESS CLOCK FAMILY; or bash replay.sh --scalar ORDERBOX' >&2
  exit 2
fi
sources=()
for src in "$@"; do sources+=("$(realpath "$src")"); done
next=0
lean="$(command -v "${LEAN_BIN:-lean}")"
case "$lean" in /*) ;; *) lean="$PWD/$lean" ;; esac
cd "$project"
sha256sum -c SHA256SUMS
reported="$("$lean" --version)"
printf '%s\n' "$reported"
case "$reported" in
  "Lean (version 4.28.0, "*"commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b, Release)" ) ;;
  *) printf '%s\n' 'Expected official Lean 4.28.0 release' >&2; exit 1 ;;
esac
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
unpack() {
  local name="$1"
  local src="${sources[$next]}" wanted
  next=$((next+1))
  if [[ -d "$src" ]]; then
    mkdir -p "$tmp/$name"
    cp -a "$src/." "$tmp/$name/"
  else
    wanted="$(awk -v f="A303656Lean$name.zip" '$2==f {print $1}' "$project/SCALAR_DEPENDENCY.sha256" "$project/DIGITS_DEPENDENCIES.sha256")"
    printf '%s  %s\n' "$wanted" "$src" | sha256sum -c -
    unzip -q "$src" -d "$tmp/$name"
  fi
  (cd "$tmp/$name" && sha256sum --quiet -c SHA256SUMS)
}
unpack OrderBox3660
cp "$tmp/OrderBox3660"/{OrderBox,Native3660}.lean ./*.lean \
  SCALAR_OUTPUT.txt DIGITS_OUTPUT.txt lean-toolchain "$tmp/"
cd "$tmp"
export LEAN_PATH="$tmp"
for m in OrderBox Native3660; do
  if ! "$lean" -o "$m.olean" "$m.lean" >> dependency-axioms.log 2>&1; then
    cat dependency-axioms.log >&2
    exit 1
  fi
done
"$lean" -o ImprovedPanel3665.olean ImprovedPanel3665.lean | tee scalar.log
cmp SCALAR_OUTPUT.txt scalar.log
printf '%s\n' 'Cold replay passed for both improved scalar bases and uniform repair.'
if "$scalar"; then exit 0; fi
for name in UniformOddDepth NestedSplit3557 SplitLabels3563 FiniteMenu SparseRejection \
  OddInertNorm3557 InertPrimeFreshness3557 DoubleClock3634 PrimePowerFamily3634; do
  unpack "$name"
done
cp SplitLabels3563/{deps/,}*.lean \
  InertPrimeFreshness3557/prior/{SplitReflection3557,FreshnessLock3557}.lean \
  InertPrimeFreshness3557/{InertPrime3557,FreshWitness3557,FullStateReturn3557}.lean \
  NestedSplit3557/{NestedSplit3557,PellBinary3557}.lean \
  OddInertNorm3557/{InertNonresidue,OddInertNorm}.lean OddInertNorm3557/prior/InertSquareDescent.lean \
  UniformOddDepth/{UniformOddDepth,CongruenceJoin,UniformLockJoin}.lean \
  FiniteMenu/A303656Menu.lean SparseRejection/A303656Sparse.lean \
  DoubleClock3634/{PellPeriodLocks,DoubleClock3634}.lean \
  PrimePowerFamily3634/{MatrixPowerLift,PellPrimePower}.lean .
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
  PellPeriodLocks DoubleClock3634 MatrixPowerLift PellPrimePower
)
for m in "${deps[@]}"; do
  if ! "$lean" -o "$m.olean" "$m.lean" >> dependency-axioms.log 2>&1; then
    cat dependency-axioms.log >&2
    exit 1
  fi
done
"$lean" RepairDigits3665.lean | tee digits.log
cmp DIGITS_OUTPUT.txt digits.log
printf '%s\n' 'Cold replay passed for the actual lifted repair routes and published digits.'
