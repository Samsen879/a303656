#!/usr/bin/env bash
set -euo pipefail
case "${1:-}" in
  "") core=false ;;
  --core) core=true ;;
  *) printf 'Usage: %s [--core]\n' "$0" >&2; exit 2 ;;
esac
lean="$(command -v "${LEAN_BIN:-lean}")"
case "$lean" in /*) ;; *) lean="$PWD/$lean" ;; esac
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
reported="$("$lean" --version)"
printf '%s\n' "$reported"
case "$reported" in
  "Lean (version 4.28.0, "*"commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b, Release)" ) ;;
  *) printf '%s\n' 'Expected the official Lean 4.28.0 release.' >&2; exit 1 ;;
esac
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
cp prior/*.lean ./*.lean *_OUTPUT.txt lean-toolchain "$tmp/"
cd "$tmp"
export LEAN_PATH="$tmp"
"$lean" -o MatrixPowerLift.olean MatrixPowerLift.lean > dependency-axioms.log
"$lean" -o TerminalParity.olean TerminalParity.lean >> dependency-axioms.log
"$lean" -o OddPrimeLift.olean OddPrimeLift.lean >> dependency-axioms.log
if grep -E 'sorryAx|ofReduceBool|Lean.trustCompiler' dependency-axioms.log; then
  exit 1
fi
{
  "$lean" -o PellMatrixDigit.olean PellMatrixDigit.lean
  "$lean" -o PellMatrixResidual.olean PellMatrixResidual.lean
} | tee core.log
cmp CORE_OUTPUT.txt core.log
printf '%s\n' 'Cold replay passed for the matrix digit and exact residual depths.'
if "$core"; then exit 0; fi
"$lean" NativePellDigit59.lean | tee native.log
cmp NATIVE_OUTPUT.txt native.log
printf '%s\n' 'Cold replay passed for both native phases and the trace countercontrol.'
