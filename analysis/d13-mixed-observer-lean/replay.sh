#!/bin/sh
set -eu
if [ "$#" -ne 1 ]; then
  printf '%s\n' 'Usage: sh replay.sh /path/to/prior-source-archives' >&2
  exit 1
fi
deps=$(cd "$1" && pwd)
cd "$(dirname "$0")"
build=$(mktemp -d)
trap 'rm -rf "$build"' EXIT HUP INT TERM
check_unpack() {
  actual=$(sha256sum "$deps/$1")
  if [ "${actual%% *}" != "$2" ]; then
    printf 'Unexpected digest for %s\n' "$deps/$1" >&2
    exit 1
  fi
  unzip -q "$deps/$1" -d "$build/$3"
}
check_unpack Q6cObservationPowerset-Std.zip 3e2a796723f5aff2f6b02999529952ecc7d045a48c9ed59d19e17e31fbd3217f powerset
check_unpack Q6cObservationClosure-Std.zip 3f20ea39bf937dc82de4acacf0e880ef60db830deec2f723077dbc7861815562 closure
check_unpack Q6cStationaryObserver-Std.zip 5676b140b2e5985a1b0a33dd29117cc44c05fc10ef2de0d24f556aab4348c21c stationary
check_unpack Q6cJointReceiverCut-Std.zip 822b20c6ca41334ee63585fd133d5025187af27320ccd3da484fa0d88d6527e2 joint
check_unpack Q6cReceiverReconstruction-Std.zip 566477d09550f703c8b5877df5d27c6f0b69eab4537c7c1787c4e6ec6261eeeb receiver
check_unpack Q6cNativeF34-Std.zip e0effbb96d697e4d3803b7c8c58d9cb6723cecaebb27a9980ceebea3196ae685 f34

sha256sum -c SHA256SUMS
version=$(lean --version)
printf '%s\n' "$version"
case "$version" in
  'Lean (version 4.28.0, '*) ;;
  *) printf '%s\n' 'Expected Lean 4.28.0' >&2; exit 1 ;;
esac
python3 -I -B export_148417_tag1.py "$build/f34/NativeF34Data.lean" > "$build/Native148417Tag1Data.lean"
cmp Native148417Tag1Data.lean "$build/Native148417Tag1Data.lean"
cp "$build/powerset/ObservationPowerset.lean" "$build/closure/ObservationClosure.lean" \
   "$build/stationary/StationaryObserver.lean" "$build/joint/JointReceiverCut.lean" \
   "$build/receiver/TwoRadicand.lean" "$build/receiver/ReceiverReconstruction.lean" \
   "$build/f34/ClippedCRT.lean" "$build/f34/NativeF34Data.lean" \
   MixedObserver.lean Native148417Tag1.lean lean-toolchain "$build/"
(
  cd "$build"
  export LEAN_PATH="$build"
  for file in TwoRadicand ReceiverReconstruction JointReceiverCut ClippedCRT NativeF34Data \
              ObservationPowerset ObservationClosure StationaryObserver MixedObserver Native148417Tag1Data; do
    lean -DwarningAsError=true -o "$file.olean" "$file.lean"
  done
  lean -DwarningAsError=true Native148417Tag1.lean
) > "$build/audit.log" 2>&1 || { cat "$build/audit.log"; exit 1; }
awk '
  /^.(MixedObserver|Native148417Tag1)\./ && /axioms/ {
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
  END { if (bad || checked != 21) exit 1; print "Audited " checked " declarations." }
' "$build/audit.log"
