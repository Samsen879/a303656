#!/bin/sh
set -eu
absolute_path() {
  case "$1" in /*) printf '%s\n' "$1" ;; *) printf '%s\n' "$PWD/$1" ;; esac
}
prior=""
archive=""
case "$#" in
  0) ;;
  2)
    prior=$(absolute_path "$1")
    archive=$(absolute_path "$2")
    ;;
  *)
    printf '%s\n' 'Usage: sh replay.sh [compact-f34-dir original-archive.zip]' >&2
    exit 1
    ;;
esac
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
version=$(lean --version)
printf '%s\n' "$version"
case "$version" in
  'Lean (version 4.28.0, '*) ;;
  *) printf '%s\n' 'Expected Lean 4.28.0' >&2; exit 1 ;;
esac
build=$(mktemp -d)
trap 'rm -rf "$build"' EXIT HUP INT TERM
cp TwoRadicand.lean ReceiverReconstruction.lean ReceiverToy.lean lean-toolchain "$build/"
expected=13
if [ -n "$prior" ]; then
  require_digest "$prior/SHA256SUMS" fe21d4f0ab040daa6237271e1d2d30d234f56cff1a4619ec1f8ca754e53a6ae6
  (cd "$prior" && sha256sum -c SHA256SUMS)
  python3 -I -B "$prior/export_f34.py" "$archive" > "$build/NativeF34Data.lean"
  cp "$prior/export_f34.py" "$prior/upstream-3337-receipt.json" "$build/"
  python3 -I -B export_circle_control.py "$archive" "$build" > "$build/ReceiverControlData.lean"
  require_digest "$build/NativeF34Data.lean" 9fdf22eb2ee4cecf496c91fbb6a70dc965efc0043abca8214eacff4d0dd9f27f
  require_digest "$build/ReceiverControlData.lean" 7c3494ec9385329309883b6b58c5ce08a683d68152c77eabc86afbdcc0752bf6
  cp ReceiverArchived.lean "$build/"
  expected=18
fi
(
  cd "$build"
  export LEAN_PATH="$build"
  lean -DwarningAsError=true -o TwoRadicand.olean TwoRadicand.lean
  lean -DwarningAsError=true -o ReceiverReconstruction.olean ReceiverReconstruction.lean
  lean -DwarningAsError=true ReceiverToy.lean
  if [ -n "$prior" ]; then
    lean -DwarningAsError=true -o NativeF34Data.olean NativeF34Data.lean
    lean -DwarningAsError=true -o ReceiverControlData.olean ReceiverControlData.lean
    lean -DwarningAsError=true ReceiverArchived.lean
  fi
) > "$build/audit.log" 2>&1 || { cat "$build/audit.log"; exit 1; }
cat "$build/audit.log"
awk -v expected="$expected" '
  /depends on axioms: \[/ {
    text = $0
    sub(/^.*depends on axioms: \[/, "", text)
    sub(/\].*$/, "", text)
    n = split(text, axioms, /, */)
    for (i = 1; i <= n; ++i)
      if (axioms[i] != "propext" && axioms[i] != "Classical.choice" && axioms[i] != "Quot.sound")
        bad = 1
  }
  /^.Receiver(Reconstruction|Toy|Archived)\./ && /axioms/ { checked++ }
  END { if (bad || checked != expected) exit 1 }
' "$build/audit.log"
