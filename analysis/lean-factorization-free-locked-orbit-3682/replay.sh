#!/usr/bin/env bash
set -euo pipefail
core=false
if [[ "${1:-}" == "--core" ]]; then
  core=true
  shift
fi
project="$(cd "$(dirname "$0")" && pwd)"
if ! "$core" && (( $# != 9 )); then
  printf '%s\n' 'Usage: bash replay.sh UNIFORM NESTED CLASSIFICATION NORM FRESHNESS CLOCK FAMILY NATIVE LCM; or bash replay.sh --core' >&2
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
cp prior/*.lean LockedOrbit.lean EvenCofinal3682.lean NativeLocked3682.lean \
  CORE_OUTPUT.txt NATIVE_OUTPUT.txt lean-toolchain "$tmp/"
cd "$tmp"
export LEAN_PATH="$tmp"
"$lean" -o CongruenceJoin.olean CongruenceJoin.lean > dependency-axioms.log
{
  "$lean" -o LockedOrbit.olean LockedOrbit.lean
  "$lean" -o EvenCofinal3682.olean EvenCofinal3682.lean
} | tee core.log
cmp CORE_OUTPUT.txt core.log
printf '%s\n' 'Cold replay passed for the cyclic tests and even cofinal locks.'
if "$core"; then exit 0; fi
unpack() {
  local name="$1"
  local src="${sources[$next]}" expected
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
}
for name in UniformOddDepth NestedSplit3557 SplitLabels3563 OddInertNorm3557 \
  InertPrimeFreshness3557 DoubleClock3634 PrimePowerFamily3634 NativePellOrder PellOrderLcm3676; do
  unpack "$name"
done
cmp CongruenceJoin.lean UniformOddDepth/CongruenceJoin.lean
python3 -I -B - <<'PY'
from pathlib import Path

s = Path('PellOrderLcm3676/NativePhase3676.lean').read_text()
pieces = [
    s[s.index('private theorem mod_mul'):s.index('private theorem mod_add')],
    s[s.index('private theorem pow_congr'):s.index('private theorem prime_dvd_mul')],
]
for i in range(len(pieces)):
    for name in ('mod_mul', 'pow_congr', 'pow_reduce'):
        pieces[i] = pieces[i].replace(f'private theorem {name}', f'theorem {name}')
expected = 'import Std\n\nnamespace NativePhase3676\n\n' + ''.join(pieces) + '\nend NativePhase3676\n'
assert Path('ModPower3676.lean').read_text() == expected
PY
cp SplitLabels3563/{deps/,}*.lean \
  InertPrimeFreshness3557/prior/{SplitReflection3557,FreshnessLock3557}.lean \
  InertPrimeFreshness3557/{InertPrime3557,FreshWitness3557,FullStateReturn3557}.lean \
  NestedSplit3557/{NestedSplit3557,PellBinary3557}.lean \
  OddInertNorm3557/{InertNonresidue,OddInertNorm}.lean OddInertNorm3557/prior/InertSquareDescent.lean \
  UniformOddDepth/{UniformOddDepth,UniformLockJoin}.lean \
  DoubleClock3634/PellPeriodLocks.lean PrimePowerFamily3634/{MatrixPowerLift,PellPrimePower}.lean \
  NativePellOrder/NativePellOrder.lean PellOrderLcm3676/PellOrderLcm.lean .
deps=(
  SyncResidues Chart3563 ChartAdapter EvenChart3563 RemainingCharts3563
  PellReduction3558 PellPhases3558 HighBridge3558
  LowSlices3560 LowSquareClasses FiniteLehmer3560
  OrientedNorm14 D14TwoAdic EvenB2Closure3560
  OrientedNorm46 DyadicQuadratic EvenA2Closure3560
  OrientedGaussian5 GaussianUnit5 A3Closure3560 SplitLabels3563
  SplitReflection3557 FreshnessLock3557 InertPrime3557 FreshWitness3557 FullStateReturn3557
  NestedSplit3557 PellBinary3557 InertSquareDescent InertNonresidue OddInertNorm
  UniformOddDepth UniformLockJoin PellPeriodLocks MatrixPowerLift PellPrimePower
  NativePellOrder PellOrderLcm ModPower3676
)
for m in "${deps[@]}"; do
  if ! "$lean" -o "$m.olean" "$m.lean" >> dependency-axioms.log 2>&1; then
    cat dependency-axioms.log >&2
    exit 1
  fi
done
"$lean" NativeLocked3682.lean | tee native.log
cmp NATIVE_OUTPUT.txt native.log
printf '%s\n' 'Cold replay passed for the pinned native success and large-exterior obstruction.'
