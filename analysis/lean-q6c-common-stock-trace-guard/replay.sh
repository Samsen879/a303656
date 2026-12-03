#!/bin/sh
set -eu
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
cp ClippedCRT.lean SignedStockWindow.lean CommonStockRecovery.lean CommonStockControls.lean lean-toolchain "$build/"
(
  cd "$build"
  export LEAN_PATH="$build"
  lean -DwarningAsError=true -o ClippedCRT.olean ClippedCRT.lean
  lean -DwarningAsError=true -o SignedStockWindow.olean SignedStockWindow.lean
  lean -DwarningAsError=true -o CommonStockRecovery.olean CommonStockRecovery.lean
  lean -DwarningAsError=true CommonStockControls.lean
) >"$build/audit.log" 2>&1 || { cat "$build/audit.log"; exit 1; }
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
  /^.CommonStock(Recovery|Controls)\./ && /axioms/ { checked++ }
  END { if (bad || checked != 19) exit 1 }
' "$build/audit.log"
