#!/bin/sh
set -eu
cd "$(dirname "$0")"
r="$(mktemp -d)"
trap 'rm -rf "$r"' EXIT
c++ -std=c++20 -O3 -Wall -Wextra -Werror sparse_y.cpp -o "$r/direct"
c++ -std=c++20 -O3 -Wall -Wextra -Werror signed_join.cpp -o "$r/join"
python3 native_rows.py --small 0 0 20470 > "$r/small"
t=$("$r/direct" < "$r/small")
printf '%s\n' "$t"
test "$(printf '%s\n' "$t" | cut -d' ' -f3)" = 36608
for c in 0 1; do
  if [ "$c" = 0 ]; then
    n=160524943211843567078224692; expect=518416924413672
  else
    n=160524943211843567078185326; expect=515771567038436
  fi
  python3 native_rows.py "$c" 0 "$n" > "$r/rows"
  for cut in 0 1; do
    t=$("$r/join" "$cut" < "$r/rows")
    printf 'phase %s cut %s: %s\n' "$c" "$cut" "$t"
    test "$(printf '%s\n' "$t" | cut -d' ' -f1)" = "$expect"
  done
  if [ "${1-}" = '--independent' ]; then
    t=$("$r/direct" < "$r/rows")
    printf 'phase %s full x traversal: %s\n' "$c" "$t"
    test "$(printf '%s\n' "$t" | cut -d' ' -f3)" = "$expect"
  fi
done
