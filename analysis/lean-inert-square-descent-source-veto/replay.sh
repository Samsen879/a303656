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
  *) printf '%s\n' 'Expected the Lean 4.28.0 official release' >&2; exit 1 ;;
esac
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cp InertSquareDescent.lean NativeSourceVeto.lean lean-toolchain "$work/"
cp -r upstream "$work/"
cd "$work"
export LEAN_PATH="$work:$work/upstream"
set -x
"$lean_bin" -o upstream/SquareclassTransfer.olean upstream/SquareclassTransfer.lean
"$lean_bin" -o upstream/OriginalSquareclass.olean upstream/OriginalSquareclass.lean > upstream-original.log
"$lean_bin" -o upstream/NativeTransfer34.olean upstream/NativeTransfer34.lean > upstream-34.log
"$lean_bin" -o InertSquareDescent.olean InertSquareDescent.lean
"$lean_bin" NativeSourceVeto.lean | tee actual-output.txt
cmp "$root/LEAN_OUTPUT.txt" actual-output.txt
