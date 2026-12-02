#!/bin/sh
set -eu

root=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
lean=${LEAN:-lean}
version=$("$lean" --version)
case "$version" in
  *"version 4.28.0,"*"commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b,"*) ;;
  *) printf 'Expected Lean 4.28.0, got %s\n' "$version" >&2; exit 2 ;;
esac
printf '%s\n' "$version"
(cd "$root" && sha256sum -c SHA256SUMS)

build=$(mktemp -d)
trap 'rm -rf -- "$build"' EXIT
export LEAN_PATH="$build"
for mod in SignMasks H91Menu H91Counts; do
  "$lean" --root="$root" -o "$build/$mod.olean" "$root/$mod.lean"
done
"$lean" --root="$root" "$root/Audit.lean" > "$build/axioms.log"
cat "$build/axioms.log"
awk '
function check(line, count, i, names) {
  if (line !~ /\]$/) { pending = 1; buffer = line; return }
  pending = 0
  sub(/\]$/, "", line)
  gsub(/[[:space:]]/, "", line)
  count = split(line, names, ",")
  for (i = 1; i <= count; i++)
    if (names[i] != "propext" && names[i] != "Classical.choice" && names[i] != "Quot.sound")
      unexpected = 1
}
pending { check(buffer $0); next }
/ does not depend on any axioms$/ { checked++ }
/ depends on axioms: \[/ {
  checked++
  sub(/^.* depends on axioms: \[/, "")
  check($0)
}
END { if (checked != 28 || unexpected || pending) exit 1 }' "$build/axioms.log"

run_cert() {
  status=0
  actual=$("$lean" --root="$root" --run "$root/Replay.lean" "$1" "$2") || status=$?
  printf '%s\n' "$actual"
  test "$status" -eq "$3"
  test "$actual" = "$4"
}

run_cert "$root/menu.txt" "$root/valid.cert" 0 \
  'ACCEPT 21600 addresses, 462 survivors, 18 multi-sign, 480 sign incidences'
run_cert "$root/menu.txt" "$root/false-marginals.cert" 1 'REJECT exact joint mask counts'
sed 's/^intercept 2$/intercept 3/' "$root/menu.txt" > "$build/forged-menu.txt"
run_cert "$build/forged-menu.txt" "$root/valid.cert" 1 'REJECT source menu'
python3 -IB "$root/oracle.py"
