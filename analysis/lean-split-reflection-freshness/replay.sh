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
cp SplitReflection3557.lean FreshnessLock3557.lean ReflectionControls3557.lean \
  lean-toolchain LEAN_OUTPUT.txt "$tmp/"
cd "$tmp"
export LEAN_PATH="$tmp"
{
  "$lean" -o SplitReflection3557.olean SplitReflection3557.lean
  "$lean" -o FreshnessLock3557.olean FreshnessLock3557.lean
  "$lean" ReflectionControls3557.lean
} | tee replay.log
cmp LEAN_OUTPUT.txt replay.log
printf '%s\n' 'Cold replay passed for the exact reflection and freshness transfer.'
