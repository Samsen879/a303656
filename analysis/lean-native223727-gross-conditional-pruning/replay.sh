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
for module in ConditionalBounds ConditionalTree ConditioningSelection RefinementState CertifiedPruning NativeOverlap; do
  "$lean" --root="$bundle_dir" -o "$build_dir/$module.olean" "$bundle_dir/$module.lean"
done
if ! (
  for module in NativeOverlapControls NativePruning NativePruningFixtures NativePruningControls; do
    "$lean" --root="$bundle_dir" -o "$build_dir/$module.olean" "$bundle_dir/$module.lean" || exit $?
  done
  "$lean" --root="$bundle_dir" "$bundle_dir/NativePruningAudit.lean"
) > "$build_dir/axioms.log"; then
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
END { if (checked != 42 || unexpected || pending) exit 1 }' "$build_dir/axioms.log"

check_file() {
  status=0
  result=$("$lean" --root="$bundle_dir" --run "$bundle_dir/NativePruningReplay.lean" "$1" "$2" "$3") || status=$?
  if [ "$status" -ne "$4" ] || [ "$result" != "$5" ]; then
    printf 'Unexpected replay result for %s %s %s (status %s): %s\n' "$1" "$2" "$3" "$status" "$result" >&2
    exit 1
  fi
  printf '%s %s with %s %s\n' "$1" "$(basename -- "$2")" "$(basename -- "$3")" "$result"
}

model="$bundle_dir/native.model"
valid="$bundle_dir/valid.cert"
sed 's/^original 223 224 123 31 81 143 193$/original 223 224 123 31 82 143 193/' "$model" |
  cmp - "$bundle_dir/changed-label.model"
check_file conditional "$model" "$valid" 0 'KEEP [0]'
check_file gross "$model" "$valid" 0 'KEEP [2]'
check_file conditional "$model" "$bundle_dir/wide.cert" 0 'KEEP [0, 2]'
check_file gross "$model" "$bundle_dir/wide.cert" 0 'KEEP [2]'
check_file conditional "$bundle_dir/changed-label.model" "$valid" 1 'REJECT model'
check_file gross "$bundle_dir/changed-label.model" "$valid" 1 'REJECT model'
check_file conditional "$model" "$bundle_dir/forged.cert" 1 'REJECT bounds'
cp "$model" "$build_dir/reformatted.model"
printf '\n' >> "$build_dir/reformatted.model"
check_file conditional "$build_dir/reformatted.model" "$valid" 1 'REJECT model'
printf '%s\n' 'PASS native finite pruning, keep-ties, and input identity'
