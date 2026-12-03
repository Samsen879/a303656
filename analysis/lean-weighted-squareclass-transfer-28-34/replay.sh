#!/usr/bin/env bash
set -euo pipefail
root=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
cd "$root"
sha256sum -c SHA256SUMS
lean_bin=${LEAN:-lean}
version=$("$lean_bin" --version)
printf '%s\n' "$version"
case "$version" in
  *"version 4.28.0,"*"commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b"*) ;;
  *) printf '%s\n' 'Expected the Lean 4.28.0 release' >&2; exit 1 ;;
esac
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cp SquareclassTransfer.lean OriginalSquareclass.lean NativeTransfer34.lean lean-toolchain "$work/"
cd "$work"
export LEAN_PATH="$work"
set -x
"$lean_bin" -o SquareclassTransfer.olean SquareclassTransfer.lean
{ "$lean_bin" -o OriginalSquareclass.olean OriginalSquareclass.lean; "$lean_bin" NativeTransfer34.lean; } | tee actual-output.txt
cmp "$root/LEAN_OUTPUT.txt" actual-output.txt
