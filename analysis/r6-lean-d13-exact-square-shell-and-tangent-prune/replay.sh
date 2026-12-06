#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
src=$PWD
lean_bin=$(realpath "${1:-$(command -v lean)}")
version=$("$lean_bin" --version)
printf '%s\n' "$version"
[[ "$version" == *"version 4.28.0"* &&
   "$version" == *"7e01a1bf5c70fc6167d49c345d3bf80596e9a79b"* ]]
sha256sum "$lean_bin"
build=$(mktemp -d)
trap 'rm -rf "$build"' EXIT
cp D13SquareShell.lean D13MarkedStock.lean D13MarkedPanel.lean "$build/"
cd "$build"
export LEAN_PATH="$PWD"
for module in D13SquareShell D13MarkedStock D13MarkedPanel; do
  "$lean_bin" -o "$module.olean" "$module.lean" | tee "$module.audit"
done
if grep -E 'sorryAx|ofReduceBool' ./*.audit; then exit 1; fi
python3 "$src/replay.py"
bad() {
  if "$lean_bin" Mutation.lean > mutation.log 2>&1; then exit 1; fi
  grep -Fq 'proved that the proposition' mutation.log
  printf 'PASS: rejected %s mutation\n' "$1"
}
cat > Mutation.lean <<'LEAN'
import D13SquareShell
open D13SquareShell
set_option exponentiation.threshold 200000 in
example : Shell 1181 1 ((385007 : Int)^2-3^45220) := by
  unfold Shell
  decide +kernel
LEAN
bad "substituting a coarse hit for an exact-one mark"
cat > Mutation.lean <<'LEAN'
import D13SquareShell
open D13SquareShell
set_option exponentiation.threshold 200000 in
example : Shell 53 1 (Probe 1 265 ((3:Int)^20748) 2279) := by
  unfold Shell Probe
  decide +kernel
LEAN
bad "unnormalized nonunit at square precision"
