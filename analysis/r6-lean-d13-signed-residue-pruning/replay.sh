#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
src=$PWD
lean_bin=$(realpath "${1:-$(command -v lean)}")
release=$("$lean_bin" --version)
printf '%s\n' "$release"
[[ "$release" == *"version 4.28.0"* && "$release" == *"7e01a1bf5c70"* ]]
build=$(mktemp -d)
trap 'rm -rf "$build"' EXIT
cp D13ResiduePrune.lean D13NativePrune.lean D13PruneControls.lean "$build/"
cd "$build"
export LEAN_PATH=$PWD
"$lean_bin" -o D13ResiduePrune.olean D13ResiduePrune.lean | tee audit-main
"$lean_bin" -o D13NativePrune.olean D13NativePrune.lean | tee audit-native
"$lean_bin" D13PruneControls.lean | tee audit-controls
if grep -E 'sorryAx|ofReduceBool' audit-main audit-native audit-controls; then exit 1; fi
python3 "$src/replay.py"
bad() {
    if "$lean_bin" Mutation.lean > mutation.log 2>&1; then exit 1; fi
    grep -Fq 'proved that the proposition' mutation.log
    printf 'PASS: rejected %s mutation\n' "$1"
}

cat > Mutation.lean <<'LEAN'
import D13ResiduePrune
open D13ResiduePrune
example : (338 : Int)∣phaseRead 19011664125 74220 (60813%338) := by
  unfold phaseRead
  decide +kernel
LEAN
bad "swapped phase"

cat > Mutation.lean <<'LEAN'
import D13ResiduePrune
open D13ResiduePrune
example : (7 : Int)∣normRead 10796317245 (7959^2) 0 →
    (7 : Int)∣8027^2-7959^2 := by
  unfold normRead
  decide +kernel
LEAN
bad "omitted unit guard"

cat > Mutation.lean <<'LEAN'
import D13NativePrune
open D13NativePrune D13ResiduePrune
example : ∀ i : Fin 7, normRead 6 (h7 i) 3 % 7 ≠ 0 := by
  decide +kernel
LEAN
bad "restored forbidden literal-stock branch"
