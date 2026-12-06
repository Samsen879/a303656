#!/usr/bin/env bash
set -euo pipefail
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
cp prior/*.lean ./*.lean lean-toolchain LEAN_OUTPUT.txt "$tmp/"
cd "$tmp"
export LEAN_PATH="$tmp"
{
  for module in SplitReflection3557 FreshnessLock3557 ReflectionControls3557 \
      InertPrime3557 FreshWitness3557 FullStateReturn3557; do
    "$lean" -o "$module.olean" "$module.lean"
  done
  "$lean" InertPrimeControls3557.lean
} | tee replay.log
cmp LEAN_OUTPUT.txt replay.log
printf '%s\n' 'Cold replay passed for the odd inert prime, reflected quotient, and full-state return.'
