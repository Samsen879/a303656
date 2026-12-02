#!/bin/sh
set -eu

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
sha256sum -c REUSED.sha256
build=$(mktemp -d)
trap 'rm -rf -- "$build"' EXIT
export LEAN_PATH="$build"
for mod in SignedSupport MixedLabel CenteredGain MultiLabel PairEnergy LinearSupport EdgeStrict FractionalStrict StrictControls; do
  "$lean_bin" -DwarningAsError=true --root="$root" -o "$build/$mod.olean" "$root/$mod.lean"
done
"$lean_bin" -DwarningAsError=true --root="$root" "$root/Audit.lean" > "$build/axioms.log"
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
END { if (checked != 37 || unexpected || pending) exit 1 }' "$build/axioms.log"

"$lean_bin" -DwarningAsError=true --root="$root" --run "$root/ReplayStrict.lean"
