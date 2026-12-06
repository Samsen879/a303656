#!/bin/sh
set -eu
absolute_path() {
  case "$1" in /*) printf '%s\n' "$1" ;; *) printf '%s\n' "$PWD/$1" ;; esac
}
prior34=""
prior36=""
archive=""
case "$#" in
  0) ;;
  3)
    prior34=$(absolute_path "$1")
    prior36=$(absolute_path "$2")
    archive=$(absolute_path "$3")
    ;;
  *)
    printf '%s\n' 'Usage: sh replay.sh [compact-f34-dir compact-f36-dir original-archive.zip]' >&2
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
cp TwoRadicand.lean lean-toolchain "$build/"
expected=9
if [ -n "$prior34" ]; then
  require_digest "$prior34/SHA256SUMS" fe21d4f0ab040daa6237271e1d2d30d234f56cff1a4619ec1f8ca754e53a6ae6
  require_digest "$prior36/SHA256SUMS" 75e0f209f3b32c7ae05316bd8e83d779e9e6b730b16e862a728038f742a47c2b
  (cd "$prior34" && sha256sum -c SHA256SUMS)
  (cd "$prior36" && sha256sum -c SHA256SUMS)
  python3 -I -B "$prior34/export_f34.py" "$archive" > "$build/NativeF34Data.lean"
  cp "$prior34/export_f34.py" "$prior34/upstream-3337-receipt.json" "$build/"
  python3 -I -B "$prior36/export_f36.py" "$archive" "$build" > "$build/NativeF36Data.lean"
  require_digest "$build/NativeF34Data.lean" 9fdf22eb2ee4cecf496c91fbb6a70dc965efc0043abca8214eacff4d0dd9f27f
  require_digest "$build/NativeF36Data.lean" 179ccfe3b1f4d956d8d3c035857acb2d6dc2d47e5b75c97e615bbde50221ec77
  printf '%s\n' 'Pinned archive regenerated both native inputs with verified exact hashes.'
  cp "$prior34/ClippedCRT.lean" "$prior34/SignedStockWindow.lean" \
     "$prior36/NativeF36.lean" TwoRadicandControls.lean "$build/"
  expected=16
fi
(
  cd "$build"
  export LEAN_PATH="$build"
  lean -DwarningAsError=true -o TwoRadicand.olean TwoRadicand.lean
  if [ -n "$prior34" ]; then
    for source in ClippedCRT SignedStockWindow NativeF34Data NativeF36Data NativeF36; do
      lean -DwarningAsError=true -o "$source.olean" "$source.lean"
    done
    lean -DwarningAsError=true TwoRadicandControls.lean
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
  /^.TwoRadicand(Controls)?\./ && /axioms/ { checked++ }
  END { if (bad || checked != expected) exit 1 }
' "$build/audit.log"
