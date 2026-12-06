#!/usr/bin/env bash
set -euo pipefail
base=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
cd "$base"
sha256sum -c SHA256SUMS
python3 -I -B verify_inputs.py
lean_bin=${LEAN:-lean}
version=$("$lean_bin" --version)
printf '%s\n' "$version"
case "$version" in
  *"version 4.28.0,"*"commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b"*) ;;
  *) printf '%s\n' 'Expected Lean 4.28.0 release commit 7e01a1b' >&2; exit 1 ;;
esac
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cp FiniteResidue.lean Native3525.lean lean-toolchain "$work/"
cd "$work"
export LEAN_PATH="$work"
set -x
"$lean_bin" -o FiniteResidue.olean FiniteResidue.lean
"$lean_bin" Native3525.lean | tee actual-output.txt
cmp "$base/LEAN_OUTPUT.txt" actual-output.txt
