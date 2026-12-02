#!/bin/sh
set -eu

mode=lean
case $# in
  1) [ "$1" = --lean-only ] || exit 2 ;;
  2)
    mode=archives
    raw=$(realpath "$1")
    helper=$(realpath "$2") ;;
  *)
    printf '%s\n' 'Usage: sh replay.sh RAW_ZIP ORDER_HELPER | --lean-only' >&2
    exit 2 ;;
esac

root=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
cd "$root"
lean_bin=${LEAN:-lean}
version=$("$lean_bin" --version)
case "$version" in
  *"version 4.28.0,"*"commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b,"*) ;;
  *) printf 'Expected Lean 4.28.0, got %s\n' "$version" >&2; exit 2 ;;
esac
printf '%s\n' "$version"
sha256sum -c SHA256SUMS

build=$(mktemp -d)
trap 'rm -rf -- "$build"' EXIT
if [ "$mode" = archives ]; then
  python3 -B export_block31.py "$raw" "$helper" > "$build/NativeData.lean"
  cmp NativeData.lean "$build/NativeData.lean"
  printf '%s\n' 'Pinned sources regenerated identical block-31 data.'
else
  printf '%s\n' 'Lean-only replay uses the bundled decoded data.'
fi

export LEAN_PATH="$build"
for mod in ModularFold PrimeSupport OrderBridge Certificate BinaryCertificate NativeData Proofs; do
  "$lean_bin" -j 1 -M 1300 -DwarningAsError=true --root="$root" -o "$build/$mod.olean" "$root/$mod.lean"
done
"$lean_bin" -j 1 -M 1300 -DwarningAsError=true --root="$root" "$root/Audit.lean" > "$build/axioms.log"
cat "$build/axioms.log"
awk '
function check(line, count, i, names) {
  if (line !~ /\]$/) { pending = 1; buffer = line; return }
  pending = 0
  sub(/\]$/, "", line)
  gsub(/[[:space:]]/, "", line)
  count = split(line, names, ",")
  for (i = 1; i <= count; i++)
    if (names[i] != "propext" && names[i] != "Classical.choice" && names[i] != "Quot.sound")
      unexpected = 1
}
pending { check(buffer $0); next }
/ does not depend on any axioms$/ { checked++ }
/ depends on axioms: \[/ {
  checked++
  sub(/^.* depends on axioms: \[/, "")
  check($0)
}
END { if (checked != 30 || unexpected || pending) exit 1 }' "$build/axioms.log"
"$lean_bin" -j 1 -M 1300 -DwarningAsError=true --root="$root" --run "$root/Replay.lean"
