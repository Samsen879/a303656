#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
sources=$PWD
lean_bin=$(realpath "${1:-$(command -v lean)}")
version=$("$lean_bin" --version)
printf '%s\n' "$version"
[[ "$version" == *"version 4.28.0"* && "$version" == *"7e01a1bf5c70"* ]]
build=$(mktemp -d)
trap 'rm -rf "$build"' EXIT
cp D13FactorPair.lean D13FactorPairControl.lean "$build/"
cd "$build"
export LEAN_PATH="$PWD"
"$lean_bin" -o D13FactorPair.olean D13FactorPair.lean > audit-main.txt
"$lean_bin" D13FactorPairControl.lean > audit-control.txt
cat audit-main.txt audit-control.txt
if grep -E 'sorryAx|ofReduceBool' audit-main.txt audit-control.txt; then
    exit 1
fi
python3 "$sources/verify-factor-pair.py"

cat > Mutation.lean <<'LEAN'
import D13FactorPair

open D13FactorPair

example : OriginalPhase 60813 312625 74220 3588 := by
  unfold OriginalPhase
  decide +kernel
LEAN
if "$lean_bin" Mutation.lean > mutation.log 2>&1; then
    exit 1
fi
grep -Fq 'proved that the proposition' mutation.log
printf '%s\n' 'PASS: swapped original phase mutation rejected by decidable arithmetic'

cat > Mutation.lean <<'LEAN'
import D13FactorPair

open D13FactorPair

example : Band 1 5 25 24 129 1 := by
  unfold Band disc
  decide +kernel
LEAN
if "$lean_bin" Mutation.lean > mutation.log 2>&1; then
    exit 1
fi
grep -Fq 'proved that the proposition' mutation.log
printf '%s\n' 'PASS: exact lower equality mutation rejected by decidable arithmetic'
