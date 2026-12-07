#!/usr/bin/env bash
set -euo pipefail

lane=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
repo=$(git -C "$lane" rev-parse --show-toplevel)
scratch=$(mktemp -d)
trap 'rm -rf -- "$scratch"' EXIT
x4=3403ac0d9853719195b6b9cd302eb435fedba40f

make -C "$lane" BUILD="$scratch/build"
python3 -IB "$lane/measure.py" python3 -ISBu "$lane/test_kernels.py" "$scratch/build"
mkdir "$scratch/x4"
git -C "$repo" archive "$x4" analysis/wave3/X4 |
    tar -x -C "$scratch/x4" --strip-components=3
(
    cd "$scratch/x4"
    sha256sum -c --quiet SHA256SUMS
    base64 -d certificates.tar.gz.b64 | tar -xz
    sha256sum -c --quiet DATA.sha256
    python3 -B audit_inputs.py --git "$repo"
)
python3 -IB "$lane/measure.py" python3 -B "$lane/replay_x4.py" "$scratch/x4" > "$scratch/x4.jsonl"
cmp "$lane/x4-results.jsonl" "$scratch/x4.jsonl"
python3 -IB "$lane/measure.py" python3 -B "$scratch/x4/verify_results.py" "$scratch/x4"
