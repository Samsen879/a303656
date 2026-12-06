#!/bin/sh
set -eu
absolute_path() {
  case "$1" in /*) printf '%s\n' "$1" ;; *) printf '%s\n' "$PWD/$1" ;; esac
}
if [ "$#" -ne 1 ] && [ "$#" -ne 3 ]; then
  printf '%s\n' 'Usage: sh replay.sh compact-receiver-dir [compact-f34-dir original-archive.zip]' >&2
  exit 1
fi
receiver=$(absolute_path "$1")
f34=""
archive=""
if [ "$#" -ge 2 ]; then f34=$(absolute_path "$2"); fi
if [ "$#" -eq 3 ]; then archive=$(absolute_path "$3"); fi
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
require_digest "$receiver/SHA256SUMS" 74d602c1c4a2b5c3d58ad49bb4bc1e1770bfe2d6d1d95d354c22b567acb6c0ef
(cd "$receiver" && sha256sum -c SHA256SUMS)
version=$(lean --version)
printf '%s\n' "$version"
case "$version" in
  'Lean (version 4.28.0, '*) ;;
  *) printf '%s\n' 'Expected Lean 4.28.0' >&2; exit 1 ;;
esac
build=$(mktemp -d)
trap 'rm -rf "$build"' EXIT HUP INT TERM
cp "$receiver/TwoRadicand.lean" "$receiver/ReceiverReconstruction.lean" \
  JointReceiverCut.lean JointReceiverToy.lean lean-toolchain "$build/"
expected=7
if [ -n "$f34" ]; then
  require_digest "$f34/SHA256SUMS" fe21d4f0ab040daa6237271e1d2d30d234f56cff1a4619ec1f8ca754e53a6ae6
  (cd "$f34" && sha256sum -c SHA256SUMS)
  python3 -I -B "$f34/export_f34.py" "$archive" > "$build/NativeF34Data.lean"
  cp "$f34/export_f34.py" "$f34/upstream-3337-receipt.json" "$build/"
  python3 -I -B "$receiver/export_circle_control.py" "$archive" "$build" > "$build/ReceiverControlData.lean"
  python3 -I -B export_joint_control.py "$archive" "$build" "$build" > "$build/JointCutData.lean"
  require_digest "$build/NativeF34Data.lean" 9fdf22eb2ee4cecf496c91fbb6a70dc965efc0043abca8214eacff4d0dd9f27f
  require_digest "$build/ReceiverControlData.lean" 7c3494ec9385329309883b6b58c5ce08a683d68152c77eabc86afbdcc0752bf6
  require_digest "$build/JointCutData.lean" 76ef616a43fcaf90b1204ed0a4b569b35f5e25735d99a89915b4716b1b138576
  cp JointReceiverNative.lean "$build/"
  expected=15
fi
(
  cd "$build"
  export LEAN_PATH="$build"
  for source in TwoRadicand ReceiverReconstruction JointReceiverCut; do
    lean -DwarningAsError=true -o "$source.olean" "$source.lean"
  done
  lean -DwarningAsError=true JointReceiverToy.lean
  if [ -n "$f34" ]; then
    for source in NativeF34Data ReceiverControlData JointCutData; do
      lean -DwarningAsError=true -o "$source.olean" "$source.lean"
    done
    lean -DwarningAsError=true JointReceiverNative.lean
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
  /^.JointReceiver(Cut|Toy|Native)\./ && /axioms/ { checked++ }
  END { if (bad || checked != expected) exit 1 }
' "$build/audit.log"
