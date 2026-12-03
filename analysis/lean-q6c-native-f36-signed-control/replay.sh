#!/bin/sh
set -eu
if [ "$#" -ne 2 ]; then
  printf '%s\n' 'Usage: sh replay.sh compact-f34-source-directory original-archive.zip' >&2
  exit 1
fi
case "$1" in /*) prior=$1 ;; *) prior=$PWD/$1 ;; esac
case "$2" in /*) archive=$2 ;; *) archive=$PWD/$2 ;; esac
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
printf '%s  %s\n' fe21d4f0ab040daa6237271e1d2d30d234f56cff1a4619ec1f8ca754e53a6ae6 "$prior/SHA256SUMS" | sha256sum -c -
(cd "$prior" && sha256sum -c SHA256SUMS)
version=$(lean --version)
printf '%s\n' "$version"
case "$version" in
  'Lean (version 4.28.0, '*) ;;
  *) printf '%s\n' 'Expected Lean 4.28.0' >&2; exit 1 ;;
esac
build=$(mktemp -d)
trap 'rm -rf "$build"' EXIT HUP INT TERM
python3 -I -B "$prior/export_f34.py" "$archive" > "$build/NativeF34Data.lean"
cp "$prior/export_f34.py" "$prior/upstream-3337-receipt.json" "$build/"
python3 -I -B export_f36.py "$archive" "$build" > "$build/NativeF36Data.lean"
printf '%s  %s\n' 9fdf22eb2ee4cecf496c91fbb6a70dc965efc0043abca8214eacff4d0dd9f27f "$build/NativeF34Data.lean" | sha256sum -c -
printf '%s  %s\n' 179ccfe3b1f4d956d8d3c035857acb2d6dc2d47e5b75c97e615bbde50221ec77 "$build/NativeF36Data.lean" | sha256sum -c -
cp "$prior/ClippedCRT.lean" "$prior/SignedStockWindow.lean" NativeF36.lean lean-toolchain "$build/"
(
  cd "$build"
  export LEAN_PATH="$build"
  for source in ClippedCRT SignedStockWindow NativeF34Data NativeF36Data; do
    lean -DwarningAsError=true -o "$source.olean" "$source.lean"
  done
  lean -DwarningAsError=true NativeF36.lean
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
  /^.(NativeF36|TernaryWindow)\./ && /axioms/ { checked++ }
  END { if (bad || checked != 23) exit 1 }
' "$build/audit.log"
