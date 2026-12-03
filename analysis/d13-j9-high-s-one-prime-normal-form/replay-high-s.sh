#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
if [ "$#" -ne 2 ]; then
  printf 'usage: bash replay-high-s.sh ORDER_CAPS_ZIP HANDOFF_JSON\n' >&2
  exit 2
fi
lean_bin=$(command -v "${LEAN:-lean}")
case "$lean_bin" in /*) ;; *) lean_bin="$PWD/$lean_bin" ;; esac
(cd -- "$here" && sha256sum --quiet -c HIGH-S.SHA256)
version=$("$lean_bin" --version)
printf '%s\n' "$version"
case "$version" in
  *"version 4.28.0,"*"commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b,"*) ;;
  *) printf 'Expected Lean Std 4.28.0 release.\n' >&2; exit 1 ;;
esac
python3 -IB "$here/check_high_s.py" "$1" "$2"
build=$(mktemp -d)
trap 'rm -rf -- "$build"' EXIT
sources=(ScopeEntry ScopeData HighOnePrime HighControls)
for module in "${sources[@]}"; do cp -- "$here/$module.lean" "$build/"; done
cd -- "$build"
export LEAN_PATH="$build"
for module in "${sources[@]}"; do
  "$lean_bin" -j 1 -DwarningAsError=true -o "$module.olean" "$module.lean" | tee "$module.axioms"
done
awk '
  /does not depend on any axioms$/ { audited++ }
  /depends on axioms: / {
    audited++
    sub(/^.*depends on axioms: \[/, "")
    sub(/\]$/, "")
    n = split($0, names, ", ")
    for (i = 1; i <= n; i++)
      if (names[i] != "propext" && names[i] != "Classical.choice" && names[i] != "Quot.sound") bad = 1
  }
  END {
    if (bad || audited != 13) exit 1
    printf "Cold replay passed. Audited %d declarations.\n", audited
  }
' HighOnePrime.axioms HighControls.axioms
