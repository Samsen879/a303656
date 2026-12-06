#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
src=$PWD
lean_bin=$(realpath "${1:-$(command -v lean)}")
ver=$("$lean_bin" --version)
printf '%s\n' "$ver"
[[ "$ver" == *"version 4.28.0"* && "$ver" == *"7e01a1bf5c70fc6167d49c345d3bf80596e9a79b"* ]]
sha256sum "$lean_bin"
build=$(mktemp -d)
trap 'rm -rf "$build"' EXIT
cp D13Ratio.lean D13RatioStock.lean "$build/"
cd "$build"
export LEAN_PATH="$PWD"
for target in D13Ratio D13RatioStock; do
    "$lean_bin" -o "$target.olean" "$target.lean" | tee "$target.audit"
done
if grep -E 'sorryAx|ofReduceBool' ./*.audit; then exit 1; fi
PYTHONDONTWRITEBYTECODE=1 python3 "$src/replay.py"

bad() {
    if "$lean_bin" Mutation.lean > mutation.log 2>&1; then exit 1; fi
    grep -Fq 'proved that the proposition' mutation.log
    printf 'PASS: rejected %s mutation\n' "$1"
}
cat > Mutation.lean <<'LEAN'
import D13Ratio
example : (69 * 21 : Int) % 73 = (8 ^ 2 : Int) % 73 := by decide +kernel
LEAN
bad "restored unit square residue at 73"

cat > Mutation.lean <<'LEAN'
import D13Ratio
example : (1908 : Int) % 53 = 0 → (1908 : Int) % 2809 = 0 := by decide +kernel
LEAN
bad "ignored odd nonunit square-product valuation"

cat > Mutation.lean <<'LEAN'
import D13Ratio
open D13Ratio
example : Integral338 (Lower (312625-60813) 74220) := by
  unfold Integral338 Lower
  decide +kernel
LEAN
bad "reversed Gaussian gap"
