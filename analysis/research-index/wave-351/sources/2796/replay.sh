#!/bin/sh
set -eu

root=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
lean=${LEAN:-lean}
version=$("$lean" --version)
case "$version" in
  *"version 4.28.0,"*"commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b,"*) ;;
  *) printf 'Expected Lean 4.28.0, got %s\n' "$version" >&2; exit 2 ;;
esac

printf '%s\n' "$version"
(cd "$root" && sha256sum -c SHA256SUMS)
build=$(mktemp -d)
trap 'rm -rf -- "$build"' EXIT
export LEAN_PATH="$build"
for mod in MatrixCRT ProductCount Determinant Physical Swap Offset CRT60 Controls; do
  "$lean" --root="$root" -o "$build/$mod.olean" "$root/$mod.lean"
done
"$lean" --root="$root" "$root/Audit.lean" > "$build/axioms.log"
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
END { if (checked != 42 || unexpected || pending) exit 1 }' "$build/axioms.log"

actual=$("$lean" --root="$root" --run "$root/Replay.lean")
printf '%s\n' "$actual"
expected='PASS four classes of each Frobenius residue per type and odd determinant modulo 4
PASS mod-60 swap preserves the determinant and odd pins, including the primitive filter
PASS both shift-28 labels at offsets 0 and 2 for the native shifts 26 and 28'
test "$actual" = "$expected"
