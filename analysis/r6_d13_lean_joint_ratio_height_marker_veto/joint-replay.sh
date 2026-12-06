#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
lean_bin=$(realpath "${1:-$(command -v lean)}")
archive_sha=dd0dbb08f62349412e21ddc2d5ac8c4b0f696ba8581bbc01344939d769d7ca2e
stored=$(tar --sort=name --mtime=@0 --owner=0 --group=0 --numeric-owner \
  --mode=u+rw,go-w,go+r,a+X -cf - \
  D13Ratio.lean D13RatioStock.lean prune.py replay.py replay.sh README.md | xz -9e | sha256sum)
[[ "${stored%% *}" == "$archive_sha" ]]
printf 'PASS: reconstructed byte-exact original ratio-prune archive %s\n' "$archive_sha"
./replay.sh "$lean_bin"
audit=$("$lean_bin" D13JointKernel.lean)
printf '%s\n' "$audit"
if grep -E 'sorryAx|ofReduceBool' <<< "$audit"; then exit 1; fi
PYTHONDONTWRITEBYTECODE=1 python3 JointMarkers.py
