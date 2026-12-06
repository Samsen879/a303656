#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
lean_bin=$(command -v "${LEAN:-lean}")
case "$lean_bin" in /*) ;; *) lean_bin="$PWD/$lean_bin" ;; esac
cd -- "$here"
sha256sum --quiet -c SHA256SUMS
sha256sum --quiet -c SHA256SUMS.3134
sha256sum --quiet -c SHA256SUMS.3144
sha256sum --quiet -c SHA256SUMS.original74
sha256sum --quiet -c SHA256SUMS.3153
version=$("$lean_bin" --version)
printf '%s\n' "$version"
case "$version" in
  *"version 4.28.0,"*"commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b,"*) ;;
  *) printf 'Expected Lean Std 4.28.0 release.\n' >&2; exit 1 ;;
esac
build=$(mktemp -d)
trap 'rm -rf -- "$build"' EXIT
sources=(StockLedger NativeLedgerData LedgerChecks LedgerResume Native3134 ResumeChecks LedgerSeal NativeFourToTwo FrontierChecks NativeEarly Original74Checks NativeTerminal3153 Terminal3153Checks)
for module in "${sources[@]}"; do cp -- "$module.lean" "$build/"; done
cp -- lean-toolchain "$build/"
cd -- "$build"
export LEAN_PATH="$build"
for module in "${sources[@]}"; do
  "$lean_bin" -j 1 -M 1400 -DwarningAsError=true -o "$module.olean" "$module.lean" | tee "$module.axioms"
done
audit() {
  awk -v expected="$2" '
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
      if (bad || audited != expected) exit 1
      printf "Cold replay passed. Audited %d declarations in %s.\n", audited, FILENAME
    }
  ' "$1"
}
audit LedgerChecks.axioms 20

audit ResumeChecks.axioms 14

audit FrontierChecks.axioms 13

audit Original74Checks.axioms 12

audit Terminal3153Checks.axioms 8
