#!/bin/sh
set -eu

bundle_dir=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
lean=${LEAN:-lean}
version=$("$lean" --version)
case "$version" in
  *"version 4.28.0,"*"commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b,"*) ;;
  *) printf '%s\n' 'Expected the official Lean 4.28.0 release.' >&2; exit 2 ;;
esac

check_mode=0
if [ "${1:-}" = check ]; then
  check_mode=1
  shift
  (cd "$bundle_dir" && sha256sum --status -c SHA256SUMS)
elif [ "$#" -eq 0 ]; then
  printf '%s\n' "$version"
  (cd "$bundle_dir" && sha256sum -c SHA256SUMS)
else
  printf '%s\n' 'Usage: replay.sh [check ...]' >&2
  exit 2
fi

build_dir=$(mktemp -d)
trap 'rm -rf -- "$build_dir"' EXIT
export LEAN_PATH="$build_dir"
for mod in MovingOffset LocalObstruction H91 NormComposition TwoSquareDescent H91TwoSquares; do
  "$lean" --root="$bundle_dir" -o "$build_dir/$mod.olean" "$bundle_dir/$mod.lean"
done

run_check() {
  "$lean" --root="$bundle_dir" --run "$bundle_dir/Check.lean" "$@"
}

if [ "$check_mode" -eq 1 ]; then
  run_check "$@"
  exit
fi

"$lean" --root="$bundle_dir" "$bundle_dir/GlobalControls.lean" > "$build_dir/axioms.log"
cat "$build_dir/axioms.log"
if grep -Eq 'sorryAx|Lean\.ofReduceBool|Lean\.trustCompiler' "$build_dir/axioms.log"; then
  printf '%s\n' 'Unexpected axiom in the Lean replay.' >&2
  exit 1
fi

expect_ok() {
  expected=$1
  shift
  got=$(run_check "$@")
  if [ "$got" != "$expected" ]; then
    printf 'Unexpected result\nExpected %s\nGot %s\n' "$expected" "$got" >&2
    exit 1
  fi
  printf '%s\n' "$got"
}

expect_status() {
  expected=$1
  shift
  status=0
  run_check "$@" > "$build_dir/status.log" 2>&1 || status=$?
  if [ "$status" -ne "$expected" ]; then
    cat "$build_dir/status.log" >&2
    printf 'Expected exit %s, got %s\n' "$expected" "$status" >&2
    exit 1
  fi
  printf 'PASS exit %s for %s\n' "$expected" "$*"
}

expect_ok 'OK offset=-21626500051414/5174582341 ordinate=8785721470/5384581 V=6461205380741' \
  h91 7969 504 two-squares 1765775 1828454
expect_ok 'OK offset=1995589395946 ordinate=6360495053733130 target=646120538074100' \
  h91 7969 504 integral 1995589395946 6360495053733130
expect_ok 'OK offset=124481/119271 ordinate=679770/479 V=301141' \
  h91 1 1 two-squares 55 546
expect_ok 'OK offset=5/12 ordinate=3/2 target=19/4' \
  conic -2 1 15/8 3/2 -3 norm 1/2 3/2
expect_status 1 h91 7969 504 two-squares 1765775 1828455
expect_status 1 h91 7969 504 integral 1995589395946 6360495053733131
expect_status 1 h91 0 0 two-squares 0 0
expect_status 2 h91 7969 504 two-squares 1765775 1828454/1
printf '%s\n' 'PASS global H91 equivalence, two-step descent, and CLI controls'
