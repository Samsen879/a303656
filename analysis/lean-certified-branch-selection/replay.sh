#!/bin/sh
set -eu

bundle_dir=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
lean=${LEAN:-lean}
version=$("$lean" --version)
case "$version" in
  *"version 4.28.0,"*"commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b,"*) ;;
  *) printf 'Expected Lean 4.28.0, got %s\n' "$version" >&2; exit 2 ;;
esac
printf '%s\n' "$version"
(cd "$bundle_dir" && sha256sum -c SHA256SUMS)

build_dir=$(mktemp -d)
trap 'rm -rf -- "$build_dir"' EXIT
export LEAN_PATH="$build_dir"
for module in ConditionalBounds ConditionalTree ConditioningSelection; do
  "$lean" --root="$bundle_dir" -o "$build_dir/$module.olean" "$bundle_dir/$module.lean"
done
if ! "$lean" --root="$bundle_dir" -o "$build_dir/SelectorControls.olean" "$bundle_dir/SelectorControls.lean" > "$build_dir/axioms.log"; then
  cat "$build_dir/axioms.log"
  exit 1
fi
cat "$build_dir/axioms.log"
awk '
function check(line, count, i, names) {
  if (line !~ /\]$/) {
    pending = 1
    buffer = line
    return
  }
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
END { if (checked != 21 || unexpected || pending) exit 1 }' "$build_dir/axioms.log"

"$lean" --root="$bundle_dir" --run "$bundle_dir/SelectorReplay.lean" "$bundle_dir/pinned-synthetic.csv"
sed 's/^0,3,/0,4,/' "$bundle_dir/pinned-synthetic.csv" > "$build_dir/changed.csv"
status=0
changed=$("$lean" --root="$bundle_dir" --run "$bundle_dir/SelectorReplay.lean" "$build_dir/changed.csv") || status=$?
test "$status" -eq 1
test "$changed" = 'REJECT fixture'
printf '%s\n' "$changed"
printf '%s\n' 'PASS certified overlap selection, endpoint ordering, and ineligible mass conservation'
