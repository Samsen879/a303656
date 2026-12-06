#!/usr/bin/env bash
# Run inside the build directory with its existing LEAN_PATH.
set -euo pipefail
scope=$1
leanbin=$2
case $scope in
  31) main=Block31Scope; expected=4 ;;
  remaining) main=RemainingNative; expected=10 ;;
  all) main=JoinInherited; expected=14 ;;
  *) echo "unknown scope: $scope" >&2; exit 2 ;;
esac
{
  printf 'import %s\n\n' "$main"
  printf '#print axioms D13PrimeFloor.%s\n' inherited31_kernel inherited31_native \
    inherited31_exact_window inherited31_omitted_tail_rejected
  if [[ $scope != 31 ]]; then
    printf '#print axioms D13PrimeFloor.%s\n' inherited29_kernel inherited30_kernel \
      inherited_formerly_open_blocks inherited_formerly_open_candidate_blocks \
      inherited29_omitted_tail_rejected inherited30_omitted_tail_rejected
  fi
  if [[ $scope == all ]]; then
    printf '#print axioms D13PrimeFloor.%s\n' inherited32_kernel inherited33_kernel \
      inherited35_kernel original_candidate_inherited_floor
  fi
} > CompletionAudit.lean
"$leanbin" -j 1 -M 1300 -DwarningAsError=true CompletionAudit.lean | tee CompletionAudit.out
python3 - "$expected" <<'PY'
from pathlib import Path
import re
import sys
allowed = {"propext", "Classical.choice", "Quot.sound"}
lines = Path("CompletionAudit.out").read_text().splitlines()
expected = int(sys.argv[1])
assert len(lines) == expected, lines
for line in lines:
    match = re.fullmatch(r"'D13PrimeFloor\.\w+' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)", line)
    assert match is not None, line
    assert not match[1] or set(match[1].split(", ")) <= allowed, line
print(f"Lean 4.28.0 verified {expected} declaration axiom checks")
PY
