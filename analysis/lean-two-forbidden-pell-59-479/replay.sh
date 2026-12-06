#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
sha256sum -c SHA256SUMS

lean="$(command -v "${LEAN_BIN:-lean}")"
case "$lean" in
  /*) ;;
  *) lean="$PWD/$lean" ;;
esac
version="$(cat lean-toolchain)"
version="${version##*:v}"
reported="$("$lean" --version)"
printf '%s\n' "$reported"
case "$reported" in
  "Lean (version $version, "*) ;;
  *) printf '%s\n' "Expected Lean $version" >&2; exit 1 ;;
esac

scratch="$(mktemp -d)"
trap 'rm -rf -- "$scratch"' EXIT
cp TwoForbidden.lean PellPair.lean NativeClocks.lean lean-toolchain LEAN_OUTPUT.txt "$scratch/"
cd "$scratch"
export LEAN_PATH="$scratch"
{
  "$lean" -o TwoForbidden.olean TwoForbidden.lean
  "$lean" -o PellPair.olean PellPair.lean
  "$lean" NativeClocks.lean
} | tee replay.log
cmp LEAN_OUTPUT.txt replay.log
printf '%s\n' "Cold replay passed."
