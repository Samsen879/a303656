#!/bin/sh
set -eu

bundle_dir=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
lean=${LEAN:-lean}
version=$("$lean" --version)
case "$version" in
  *"version 4.28.0,"*"commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b,"*) ;;
  *) printf '%s\n' 'Expected the official Lean 4.28.0 release.' >&2; exit 2 ;;
esac
printf '%s\n' "$version"
(cd "$bundle_dir" && sha256sum -c SHA256SUMS)

build_dir=$(mktemp -d)
trap 'rm -rf -- "$build_dir"' EXIT
export LEAN_PATH="$build_dir"
for module in MovingOffset LocalObstruction Inert H91 OddValuation ClockLift ClockPower; do
  "$lean" --root="$bundle_dir" -o "$build_dir/$module.olean" "$bundle_dir/$module.lean"
done

"$lean" --root="$bundle_dir" "$bundle_dir/OddControls.lean" > "$build_dir/axioms.log"
"$lean" --root="$bundle_dir" "$bundle_dir/H91Clock199.lean" >> "$build_dir/axioms.log"
cat "$build_dir/axioms.log"
if grep -Eq 'sorryAx|Lean\.ofReduceBool|Lean\.trustCompiler' "$build_dir/axioms.log"; then
  printf '%s\n' 'Unexpected axiom in the Lean replay.' >&2
  exit 1
fi

cat > "$build_dir/FalseCertificate.lean" <<'LEAN'
import OddValuation
open MovingOffset
example : (OddCertificate.mk 2 9 0 3).check 3 (2/9) = true := by
  have rejected : (OddCertificate.mk 2 9 0 3).check 3 (2/9) = false := by decide +kernel
  rw [rejected]
  decide
LEAN
if "$lean" --root="$build_dir" "$build_dir/FalseCertificate.lean" > "$build_dir/false.log" 2>&1; then
  printf '%s\n' 'A false certificate was accepted.' >&2
  exit 1
fi
grep -F 'false = true' "$build_dir/false.log"
grep -Fx 'is false' "$build_dir/false.log"
printf '%s\n' 'PASS odd valuations, denominator removal, p=199 lifted clock, and mutation rejection'
