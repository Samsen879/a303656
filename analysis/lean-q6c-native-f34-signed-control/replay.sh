#!/bin/sh
set -eu
archive=""
if [ "$#" -ne 1 ]; then
  printf '%s\n' 'Usage: sh replay.sh original-archive.zip' >&2
  exit 1
fi
if [ "$#" -eq 1 ]; then
  case "$1" in /*) archive=$1 ;; *) archive=$PWD/$1 ;; esac
fi
cd "$(dirname "$0")"
if command -v sha256sum >/dev/null 2>&1; then
  sha256sum -c SHA256SUMS
else
  shasum -a 256 -c SHA256SUMS
fi
version=$(lean --version)
printf '%s\n' "$version"
case "$version" in
  'Lean (version 4.28.0, '*) ;;
  *) printf '%s\n' 'Expected Lean 4.28.0' >&2; exit 1 ;;
esac
build=$(mktemp -d)
trap 'rm -rf "$build"' EXIT HUP INT TERM
python3 -I -B export_f34.py "$archive" > "$build/NativeF34Data.lean"
python3 -I -B -c 'import hashlib, pathlib, sys; assert hashlib.sha256(pathlib.Path(sys.argv[1]).read_bytes()).hexdigest() == "9fdf22eb2ee4cecf496c91fbb6a70dc965efc0043abca8214eacff4d0dd9f27f"' "$build/NativeF34Data.lean"
printf '%s\n' 'Archive regenerated exact hash-pinned Lean data.'
cp ClippedCRT.lean SignedStockWindow.lean CommonStockRecovery.lean NativeF34.lean lean-toolchain "$build/"
(
  cd "$build"
  export LEAN_PATH="$build"
  for source in ClippedCRT SignedStockWindow CommonStockRecovery NativeF34Data; do
    lean -DwarningAsError=true -o "$source.olean" "$source.lean"
  done
  lean -DwarningAsError=true NativeF34.lean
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
  /^.NativeF34\./ && /axioms/ { checked++ }
  END { if (bad || checked != 16) exit 1 }
' "$build/audit.log"
