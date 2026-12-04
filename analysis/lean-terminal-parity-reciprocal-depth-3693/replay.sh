#!/usr/bin/env bash
set -euo pipefail
core=false
if [[ "${1:-}" == "--core" ]]; then
  core=true
  shift
fi
project="$(cd "$(dirname "$0")" && pwd)"
if ! "$core" && (( $# != 6 )); then
  printf '%s\n' 'Usage: bash replay.sh UNIFORM NESTED CLASSIFICATION NORM FRESHNESS CLOCK; or bash replay.sh --core' >&2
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
cp ./*.lean CORE_OUTPUT.txt NATIVE_OUTPUT.txt lean-toolchain "$tmp/"
cd "$tmp"
export LEAN_PATH="$tmp"
{
  "$lean" -o TerminalParity.olean TerminalParity.lean
  "$lean" -o ReciprocalDepth.olean ReciprocalDepth.lean
} | tee core.log
cmp CORE_OUTPUT.txt core.log
printf '%s\n' 'Cold replay passed for terminal parity and reciprocal depths.'
if "$core"; then exit 0; fi
for name in UniformOddDepth NestedSplit3557 SplitLabels3563 OddInertNorm3557 \
  InertPrimeFreshness3557 DoubleClock3634; do
  src="${sources[$next]}"
  next=$((next+1))
  if [[ -d "$src" ]]; then
    mkdir -p "$tmp/$name"
    cp -a "$src/." "$tmp/$name/"
  else
    expected="$(awk -v f="A303656Lean$name.zip" '$2==f {print $1}' "$project/DEPENDENCIES.sha256")"
    printf '%s  %s\n' "$expected" "$src" | sha256sum -c -
    unzip -q "$src" -d "$tmp/$name"
  fi
  (cd "$tmp/$name" && sha256sum --quiet -c SHA256SUMS)
done
cp SplitLabels3563/{deps/,}*.lean \
  InertPrimeFreshness3557/prior/{SplitReflection3557,FreshnessLock3557}.lean \
  InertPrimeFreshness3557/{InertPrime3557,FreshWitness3557,FullStateReturn3557}.lean \
  NestedSplit3557/{NestedSplit3557,PellBinary3557}.lean \
  OddInertNorm3557/{InertNonresidue,OddInertNorm}.lean OddInertNorm3557/prior/InertSquareDescent.lean \
  UniformOddDepth/{UniformOddDepth,CongruenceJoin,UniformLockJoin}.lean \
  DoubleClock3634/PellPeriodLocks.lean .
deps=(
  SyncResidues Chart3563 ChartAdapter EvenChart3563 RemainingCharts3563
  PellReduction3558 PellPhases3558 HighBridge3558
  LowSlices3560 LowSquareClasses FiniteLehmer3560
  OrientedNorm14 D14TwoAdic EvenB2Closure3560
  OrientedNorm46 DyadicQuadratic EvenA2Closure3560
  OrientedGaussian5 GaussianUnit5 A3Closure3560 SplitLabels3563
  SplitReflection3557 FreshnessLock3557 InertPrime3557 FreshWitness3557 FullStateReturn3557
  NestedSplit3557 PellBinary3557 InertSquareDescent InertNonresidue OddInertNorm
  UniformOddDepth CongruenceJoin UniformLockJoin PellPeriodLocks
)
for m in "${deps[@]}"; do
  if ! "$lean" -o "$m.olean" "$m.lean" >> dependency-axioms.log 2>&1; then
    cat dependency-axioms.log >&2
    exit 1
  fi
done
"$lean" NativeTerminal3693.lean | tee native.log
cmp NATIVE_OUTPUT.txt native.log
printf '%s\n' 'Cold replay passed for the exact p=59 reciprocal and two-phase controls.'
