#!/usr/bin/env bash
set -euo pipefail
core=false
if [[ "${1:-}" == "--core" ]]; then core=true; fi
project="$(cd "$(dirname "$0")" && pwd)"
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
cp prior/TerminalParity.lean OddPrimeLift.lean ExpResidualLift.lean NativeOddLift59.lean \
  CORE_OUTPUT.txt NATIVE_OUTPUT.txt lean-toolchain "$tmp/"
cd "$tmp"
export LEAN_PATH="$tmp"
"$lean" -o TerminalParity.olean TerminalParity.lean > dependency-axioms.log
{
  "$lean" -o OddPrimeLift.olean OddPrimeLift.lean
  "$lean" -o ExpResidualLift.olean ExpResidualLift.lean
} | tee core.log
cmp CORE_OUTPUT.txt core.log
printf '%s\n' 'Cold replay passed for the odd-prime lift and normalized isometry.'
if "$core"; then exit 0; fi
"$lean" NativeOddLift59.lean | tee native.log
cmp NATIVE_OUTPUT.txt native.log
printf '%s\n' 'Cold replay passed for the p=59 lift control.'
