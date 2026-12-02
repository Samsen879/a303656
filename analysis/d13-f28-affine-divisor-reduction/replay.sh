#!/usr/bin/env bash
set -euo pipefail
case "$#" in
  0) archive="" ;;
  1) archive=$(realpath -- "$1") ;;
  *) echo "Usage: bash replay.sh [PINNED_F28_ZIP]" >&2; exit 2 ;;
esac

lean_bin=$(command -v "${LEAN_BIN:-lean}")
root=$(cd -- "$(dirname -- "$0")" && pwd)
cd "$root"
sha256sum -c SHA256SUMS
version=$("$lean_bin" --version)
case "$version" in
  "Lean (version 4.28.0, "*", commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b, Release)") ;;
  *) echo "Incorrect Lean version: $version" >&2; exit 2 ;;
esac
echo "$version"
build=$(mktemp -d)
trap 'rm -rf -- "$build"' EXIT
if [[ -n "$archive" ]]; then
  expected=e7ebe5dc29035c0a2cedafb45cc7ce74e44f9c9871ce6adf3548ac284b3bfe76
  printf '%s  %s\n' "$expected" "$archive" | sha256sum -c -
  unzip -p "$archive" CertKernel.lean > "$build/pinned-kernel.lean"
  unzip -p "$archive" CertData.lean > "$build/pinned-data.lean"
  cmp UpstreamCertKernel.lean "$build/pinned-kernel.lean"
  cmp ArchivedData.lean "$build/pinned-data.lean"
  echo "Both upstream source members match the pinned f[28] bundle."
fi
cat UpstreamCertKernel.lean AffineReduction.lean > "$build/CertKernel.lean"
cp ArchivedData.lean Controls.lean Audit.lean "$build"
cd "$build"
export LEAN_PATH="$build"
opts=(-j 1 -M 1300 -DwarningAsError=true)
for module in CertKernel ArchivedData Controls; do
  "$lean_bin" "${opts[@]}" -o "$module.olean" "$module.lean"
done
"$lean_bin" "${opts[@]}" Audit.lean | tee audit.txt
python3 -B - <<'PY'
from pathlib import Path
import re

expected = [line.split()[-1] for line in Path("Audit.lean").read_text().splitlines()
            if line.startswith("#print axioms ")]
log = Path("audit.txt").read_text()
pat = r"^'([^']+)' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])(?:\n|$)"
rows = list(re.finditer(pat, log, re.MULTILINE))
if [m[1] for m in rows] != expected or "".join(m[0] for m in rows) != log:
    raise SystemExit("Unexpected declaration audit")
for match in rows:
    axioms = {name.strip() for name in (match[2] or "").split(",") if name.strip()}
    if not axioms <= {"propext", "Classical.choice", "Quot.sound"}:
        raise SystemExit(f"Unexpected axioms for {match[1]}: {axioms}")
print(f"Cold Lean replay passed with {len(rows)} audited declarations.")
PY
