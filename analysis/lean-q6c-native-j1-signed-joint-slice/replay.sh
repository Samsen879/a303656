#!/bin/sh
set -eu
absolute_path() {
  case "$1" in /*) printf '%s\n' "$1" ;; *) printf '%s\n' "$PWD/$1" ;; esac
}
if [ "$#" -ne 4 ]; then
  printf '%s\n' 'Usage: sh replay.sh compact-joint-dir compact-receiver-dir compact-f34-dir original-archive.zip' >&2
  exit 1
fi
joint=$(absolute_path "$1")
receiver=$(absolute_path "$2")
f34=$(absolute_path "$3")
archive=$(absolute_path "$4")
cd "$(dirname "$0")"
if command -v sha256sum >/dev/null 2>&1; then
  sha256sum -c SHA256SUMS
else
  shasum -a 256 -c SHA256SUMS
fi
require_digest() {
  if command -v sha256sum >/dev/null 2>&1; then
    observed=$(sha256sum "$1")
  else
    observed=$(shasum -a 256 "$1")
  fi
  if [ "${observed%% *}" != "$2" ]; then
    printf 'Unexpected dependency digest for %s\n' "$1" >&2
    exit 1
  fi
}
require_digest "$joint/SHA256SUMS" 8fceb9ab319a2728d7102826488b375b501048d86529286450e3d9fdceb9cc67
require_digest "$receiver/SHA256SUMS" 74d602c1c4a2b5c3d58ad49bb4bc1e1770bfe2d6d1d95d354c22b567acb6c0ef
require_digest "$f34/SHA256SUMS" fe21d4f0ab040daa6237271e1d2d30d234f56cff1a4619ec1f8ca754e53a6ae6
for dependency in "$joint" "$receiver" "$f34"; do (cd "$dependency" && sha256sum -c SHA256SUMS); done
version=$(lean --version)
printf '%s\n' "$version"
case "$version" in
  'Lean (version 4.28.0, '*) ;;
  *) printf '%s\n' 'Expected Lean 4.28.0' >&2; exit 1 ;;
esac
build=$(mktemp -d)
trap 'rm -rf "$build"' EXIT HUP INT TERM
python3 -I -B "$f34/export_f34.py" "$archive" > "$build/NativeF34Data.lean"
cp "$f34/export_f34.py" "$f34/upstream-3337-receipt.json" "$build/"
python3 -I -B export_native_band.py "$archive" "$build" > "$build/NativeBandData.lean"
require_digest "$build/NativeF34Data.lean" 9fdf22eb2ee4cecf496c91fbb6a70dc965efc0043abca8214eacff4d0dd9f27f
require_digest "$build/NativeBandData.lean" 639384c7c5f3e504742d40e8b88c04ef974df4d51cca63626752c4cc0e58fd50
cp "$joint/JointReceiverCut.lean" "$receiver/TwoRadicand.lean" "$receiver/ReceiverReconstruction.lean" \
   "$f34/ClippedCRT.lean" NativeJ1Joint.lean lean-toolchain "$build/"
(
  cd "$build"
  export LEAN_PATH="$build"
  for source in TwoRadicand ReceiverReconstruction JointReceiverCut ClippedCRT NativeF34Data NativeBandData; do
    lean -DwarningAsError=true -o "$source.olean" "$source.lean"
  done
  lean -DwarningAsError=true NativeJ1Joint.lean
) > "$build/audit.log" 2>&1 || { cat "$build/audit.log"; exit 1; }
cat "$build/audit.log"
awk '
  /depends on axioms: \[/ {
    text = $0
    sub(/^.*depends on axioms: \[/, "", text)
    sub(/\].*$/, "", text)
    n = split(text, axioms, /, */)
    for (i = 1; i <= n; ++i)
      if (axioms[i] != "propext" && axioms[i] != "Classical.choice" && axioms[i] != "Quot.sound")
        bad = 1
  }
  /^.NativeJ1Joint\./ && /axioms/ { checked++ }
  END { if (bad || checked != 20) exit 1 }
' "$build/audit.log"
