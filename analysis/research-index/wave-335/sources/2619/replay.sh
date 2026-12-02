#!/bin/sh
set -eu

bundle_dir=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
lean=${LEAN:-lean}
version=$("$lean" --version)
case "$version" in
  *"version 4.28.0,"*"commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b,"*) ;;
  *) printf '%s\n' 'Expected the official Lean 4.28.0 release.' >&2; exit 2 ;;
esac

build_dir=$(mktemp -d)
trap 'rm -rf -- "$build_dir"' EXIT
export LEAN_PATH="$build_dir"
"$lean" --root="$bundle_dir" -o "$build_dir/MovingOffset.olean" "$bundle_dir/MovingOffset.lean"
"$lean" --root="$bundle_dir" -o "$build_dir/H91.olean" "$bundle_dir/H91.lean"

run_check() {
  "$lean" --root="$bundle_dir" --run "$bundle_dir/Check.lean" "$@"
}

if [ "${1:-}" = check ]; then
  shift
  run_check "$@"
  exit
fi
if [ "$#" -ne 0 ]; then
  printf '%s\n' 'Usage: replay.sh [check ...]' >&2
  exit 2
fi

printf '%s\n' "$version"
"$lean" --root="$bundle_dir" -o "$build_dir/LocalObstruction.olean" "$bundle_dir/LocalObstruction.lean"
"$lean" --root="$bundle_dir" -o "$build_dir/Inert.olean" "$bundle_dir/Inert.lean"
"$lean" --root="$bundle_dir" "$bundle_dir/Controls.lean"
python3 -I -B "$bundle_dir/verify_fixture.py"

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
  run_check "$@" >"$build_dir/reject.log" 2>&1 || status=$?
  if [ "$status" -ne "$expected" ]; then
    cat "$build_dir/reject.log" >&2
    printf 'Expected exit %s, got %s\n' "$expected" "$status" >&2
    exit 1
  fi
}

expect_ok 'OK offset=1995589395946 ordinate=6360495053733130 target=646120538074100' \
  h91 7969 504 integral 1995589395946 6360495053733130
expect_ok 'OK offset=1995589395946 ordinate=6360495053733130 target=646120538074100' \
  h91 7969 504 norm 21095375574144200 6360495053733130
expect_ok 'OK offset=5/12 ordinate=3/2 target=19/4' \
  conic -2 1 15/8 3/2 -3 norm 1/2 3/2
expect_ok 'OK offset=-7/3 ordinate=1 target=-11' \
  conic 11 0 1 0 0 offset -7/3 1
expect_ok 'OK offset=-1/3 ordinate=0 target=0' \
  conic 2 0 0 1 3 norm 0 0
expect_ok 'OK offset=2 ordinate=7 target=9' \
  conic 0 3 1 4 2 offset 2 7
expect_status 1 h91 7969 504 integral 1995589395946 6360495053733131
expect_status 1 conic 11 0 1 0 0 norm 0 1
expect_status 1 conic 0 3 1 4 2 norm 3 7
expect_status 2 conic -2 1 15/8 3/2 -3 norm 1/0 3/2
printf '%s\n' 'PASS Lean proofs, exact fixture replay, and CLI controls'
