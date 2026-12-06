#!/usr/bin/env bash
set -euo pipefail
if [ "$#" -ne 2 ]; then
  printf '%s\n' 'Usage: bash replay.sh pell-bridge.zip low-slices.zip' >&2
  exit 2
fi
pell="$(realpath -- "$1")"
low="$(realpath -- "$2")"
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
cp OrientedNorm46.lean DyadicQuadratic.lean EvenA2Closure3560.lean DEPENDENCIES.sha256 \
  LEAN_OUTPUT.txt lean-toolchain "$tmp/"
copy_inputs() {
  local source="$1"
  shift
  local filename
  for filename; do
    if [ -d "$source" ]; then
      cp -- "$source/$filename" "$tmp/$filename"
    else
      unzip -p "$source" "$filename" > "$tmp/$filename"
    fi
  done
}
copy_inputs "$pell" PellReduction3558.lean PellPhases3558.lean
copy_inputs "$low" LowSlices3560.lean LowSquareClasses.lean FiniteLehmer3560.lean
cd "$tmp"
sha256sum -c DEPENDENCIES.sha256
export LEAN_PATH="$tmp"
for module in PellReduction3558 PellPhases3558 LowSlices3560 LowSquareClasses FiniteLehmer3560; do
  "$lean" -o "$module.olean" "$module.lean" >> dependency-axioms.log
done
{
  "$lean" -o OrientedNorm46.olean OrientedNorm46.lean
  "$lean" -o DyadicQuadratic.olean DyadicQuadratic.lean
  "$lean" EvenA2Closure3560.lean
} | tee replay.log
cmp LEAN_OUTPUT.txt replay.log
printf '%s\n' 'Cold replay passed for the unconditional a=2 classification.'
