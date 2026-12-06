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
"$lean" --root="$bundle_dir" -o "$build_dir/ConditionalBounds.olean" "$bundle_dir/ConditionalBounds.lean"
if ! "$lean" --root="$bundle_dir" -o "$build_dir/ConditionalControls.olean" "$bundle_dir/ConditionalControls.lean" > "$build_dir/axioms.log"; then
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
END { if (checked != 16 || unexpected || pending) exit 1 }' "$build_dir/axioms.log"

accepted=$("$lean" --root="$bundle_dir" --run "$bundle_dir/Replay.lean" "$bundle_dir/valid.cert")
test "$accepted" = ACCEPT
printf '%s\n' "valid.cert $accepted"
for cert in forged-upper.cert forged-lower.cert; do
  status=0
  result=$("$lean" --root="$bundle_dir" --run "$bundle_dir/Replay.lean" "$bundle_dir/$cert") || status=$?
  test "$status" -eq 1
  test "$result" = REJECT
  printf '%s\n' "$cert $result"
done
printf '%s\n' 'PASS rational conditional bounds, kernel audit, and file-based controls'
