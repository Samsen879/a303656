#!/usr/bin/env bash
set -euo pipefail
if [ "$#" -ne 1 ]; then
  printf '%s\n' 'Usage: bash replay.sh pell-bridge.zip-or-directory' >&2
  exit 2
fi
deps="$(realpath -- "$1")"
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
lean="$(command -v "${LEAN_BIN:-lean}")"
case "$lean" in /*) ;; *) lean="$PWD/$lean" ;; esac
version="$(cat lean-toolchain)"
version="${version##*:v}"
reported="$("$lean" --version)"
printf '%s\n' "$reported"
case "$reported" in
  "Lean (version $version, "*) ;;
  *) printf '%s\n' "Expected Lean $version" >&2; exit 1 ;;
esac
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
cp LowSlices3560.lean LowSquareClasses.lean FiniteLehmer3560.lean \
  DEPENDENCIES.sha256 LEAN_OUTPUT.txt lean-toolchain "$tmp/"
for f in PellReduction3558.lean PellPhases3558.lean; do
  if [ -d "$deps" ]; then
    cp -- "$deps/$f" "$tmp/$f"
  else
    unzip -p "$deps" "$f" > "$tmp/$f"
  fi
done
cd "$tmp"
sha256sum -c DEPENDENCIES.sha256
export LEAN_PATH="$tmp"
"$lean" -o PellReduction3558.olean PellReduction3558.lean > dependency-axioms.log
"$lean" -o PellPhases3558.olean PellPhases3558.lean >> dependency-axioms.log
{
  "$lean" -o LowSlices3560.olean LowSlices3560.lean
  "$lean" LowSquareClasses.lean
  "$lean" FiniteLehmer3560.lean
} | tee replay.log
cmp LEAN_OUTPUT.txt replay.log
printf '%s\n' 'Cold replay passed for the certified low-exponent slices.'
