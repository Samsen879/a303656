#!/bin/sh
set -eu
if [ "$#" -ne 4 ]; then
  printf '%s\n' 'Usage: sh replay.sh digit.zip joint.zip receiver.zip f34.zip' >&2
  exit 1
fi
build=$(mktemp -d)
trap 'rm -rf "$build"' EXIT HUP INT TERM
check_unpack() {
  actual=$(sha256sum "$1")
  if [ "${actual%% *}" != "$2" ]; then
    printf 'Unexpected digest for %s\n' "$1" >&2
    exit 1
  fi
  unzip -q "$1" -d "$build/$3"
}
check_unpack "$1" e8447c771ec586893a15df397b9557ad9533ce297951bb6a68bde7c84d4aa0c7 digit
check_unpack "$2" 822b20c6ca41334ee63585fd133d5025187af27320ccd3da484fa0d88d6527e2 joint
check_unpack "$3" 566477d09550f703c8b5877df5d27c6f0b69eab4537c7c1787c4e6ec6261eeeb receiver
check_unpack "$4" e0effbb96d697e4d3803b7c8c58d9cb6723cecaebb27a9980ceebea3196ae685 f34

cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
version=$(lean --version)
printf '%s\n' "$version"
case "$version" in
  'Lean (version 4.28.0, '*) ;;
  *) printf '%s\n' 'Expected Lean 4.28.0' >&2; exit 1 ;;
esac
python3 -I -B export_148417.py "$build/f34/NativeF34Data.lean" > "$build/Native148417Data.lean"
cmp Native148417Data.lean "$build/Native148417Data.lean"
cp "$build/digit/SignedDigitCRT.lean" "$build/joint/JointReceiverCut.lean" \
   "$build/receiver/TwoRadicand.lean" "$build/receiver/ReceiverReconstruction.lean" \
   "$build/f34/ClippedCRT.lean" "$build/f34/NativeF34Data.lean" \
   BoundaryKey.lean Native148417Boundary.lean lean-toolchain "$build/"
(
  cd "$build"
  export LEAN_PATH="$build"
  for file in TwoRadicand ReceiverReconstruction JointReceiverCut ClippedCRT NativeF34Data \
              SignedDigitCRT BoundaryKey Native148417Data; do
    lean -DwarningAsError=true -o "$file.olean" "$file.lean"
  done
  lean -DwarningAsError=true Native148417Boundary.lean
) > "$build/audit.log" 2>&1 || { cat "$build/audit.log"; exit 1; }
awk '
  /^.(BoundaryKey|Native148417Boundary)\./ && /axioms/ {
    print
    checked++
    if ($0 !~ /depends on axioms: \[/) next
    sub(/^.*depends on axioms: \[/, "")
    sub(/\].*$/, "")
    n = split($0, axioms, /, */)
    for (i = 1; i <= n; ++i)
      if (axioms[i] != "propext" && axioms[i] != "Classical.choice" && axioms[i] != "Quot.sound")
        bad = 1
  }
  END { if (bad || checked != 33) exit 1; print "Audited " checked " declarations." }
' "$build/audit.log"
