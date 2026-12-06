#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
lean_bin=$(realpath "${1:-$(command -v lean)}")
axes=$(realpath "${2:?pass the pinned axes.json as the second argument}")
version=$("$lean_bin" --version)
printf '%s\n' "$version"
[[ "$version" == *"version 4.28.0"* && "$version" == *"7e01a1bf5c70fc6167d49c345d3bf80596e9a79b"* ]]
audit=$("$lean_bin" D13Address.lean)
printf '%s\n' "$audit"
if grep -E 'sorryAx|ofReduceBool' <<<"$audit"; then exit 1; fi
python3 -I -B address.py "$axes"

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cat > "$work/Mutation.lean" <<'LEAN'
import Std
example : ¬ (73 : Int)^2∣802^2-3724 := by decide +kernel
LEAN
if "$lean_bin" "$work/Mutation.lean" > "$work/mutation.log" 2>&1; then
    exit 1
fi
grep -Fq 'proved that the proposition' "$work/mutation.log"
printf '%s\n' "PASS: restoring the exact-one marker at the adverse address fails"
