#!/bin/sh
set -eu

if [ "$#" -ne 1 ]; then
  printf '%s\n' 'Usage: sh replay.sh ARCHIVE_DIR | --lean-only' >&2
  exit 2
fi
archive_dir=
if [ "$1" != --lean-only ]; then
  archive_dir=$(CDPATH='' cd -- "$1" && pwd)
fi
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
if [ -n "$archive_dir" ]; then
  python3 -B export_clips.py "$archive_dir" > "$build/NativeClips.lean"
  cmp NativeClips.lean "$build/NativeClips.lean"
  python3 -B export_clips.py "$archive_dir" --format ids > "$build/clip-owners.tsv"
  (cd "$build" && sha256sum -c "$root/CLIP-OWNERS.sha256")
  printf '%s\n' 'Pinned archive and plan replay passed.'
else
  printf '%s\n' 'Lean-only replay uses the bundled export.'
fi

export LEAN_PATH="$build"
for mod in IntervalChain Ledger NativeClips RunExpansion NativeProofs; do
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
END { if (checked != 24 || unexpected || pending) exit 1 }' "$build/axioms.log"

"$lean_bin" -DwarningAsError=true --root="$root" --run "$root/Replay.lean"
