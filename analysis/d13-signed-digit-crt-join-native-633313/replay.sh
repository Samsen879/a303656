#!/bin/sh
set -eu
absolute_path() {
  case "$1" in /*) printf '%s\n' "$1" ;; *) printf '%s\n' "$PWD/$1" ;; esac
}
if [ "$#" -lt 3 ] || [ "$#" -gt 4 ]; then
  printf '%s\n' 'Usage: sh replay.sh joint.zip receiver.zip f34.zip [original-archive.zip]' >&2
  exit 1
fi
joint=$(absolute_path "$1")
receiver=$(absolute_path "$2")
f34=$(absolute_path "$3")
archive=""
if [ "$#" -eq 4 ]; then archive=$(absolute_path "$4"); fi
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
require_digest "$joint" 822b20c6ca41334ee63585fd133d5025187af27320ccd3da484fa0d88d6527e2
require_digest "$receiver" 566477d09550f703c8b5877df5d27c6f0b69eab4537c7c1787c4e6ec6261eeeb
require_digest "$f34" e0effbb96d697e4d3803b7c8c58d9cb6723cecaebb27a9980ceebea3196ae685
version=$(lean --version)
printf '%s\n' "$version"
case "$version" in
  'Lean (version 4.28.0, '*) ;;
  *) printf '%s\n' 'Expected Lean 4.28.0' >&2; exit 1 ;;
esac
build=$(mktemp -d)
trap 'rm -rf "$build"' EXIT HUP INT TERM
unzip -q "$joint" -d "$build/joint"
unzip -q "$receiver" -d "$build/receiver"
unzip -q "$f34" -d "$build/f34"
if [ -n "$archive" ]; then
  python3 -I -B export_stock_digit.py "$archive" "$build/f34" > "$build/regenerated.lean"
  cmp StockDigitData.lean "$build/regenerated.lean"
  printf '%s\n' 'Original archive and pinned receipts regenerated the native projection byte for byte.'
fi
cp "$build/joint/JointReceiverCut.lean" "$build/receiver/TwoRadicand.lean" \
   "$build/receiver/ReceiverReconstruction.lean" "$build/f34/NativeF34Data.lean" \
   "$build/f34/ClippedCRT.lean" SignedDigitCRT.lean StockDigitData.lean Native633Digit.lean lean-toolchain "$build/"
(
  cd "$build"
  export LEAN_PATH="$build"
  for source in TwoRadicand ReceiverReconstruction JointReceiverCut ClippedCRT NativeF34Data SignedDigitCRT StockDigitData; do
    lean -DwarningAsError=true -o "$source.olean" "$source.lean"
  done
  lean -DwarningAsError=true Native633Digit.lean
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
  /^.(SignedDigitCRT|Native633Digit)\./ && /axioms/ { checked++ }
  END { if (bad || checked != 19) exit 1 }
' "$build/audit.log"
