#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 2 ]]; then
    echo "usage: bash replay_x04.sh /path/to/drat-trim /path/to/lrat-check" >&2
    exit 2
fi
drat=$(realpath "$1")
lrat=$(realpath "$2")
lane=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
repo=$(git -C "$lane" rev-parse --show-toplevel)
scratch=$(mktemp -d)
trap 'rm -rf -- "$scratch"' EXIT
pin=52b47a0e8cd369716cb5ee2d290e2f1c071312e6
base=f89ccb89c7afeb5302b2cb088a0ba002c3efb2ec
git -C "$repo" archive "$pin" analysis/wave4/codex/X04 | tar -x -C "$scratch"
mkdir -p "$scratch/analysis/wave4/tools"
git -C "$repo" show "$base:analysis/wave4/tools/fibrekit.py" > "$scratch/analysis/wave4/tools/fibrekit.py"
export GIT_DIR
GIT_DIR=$(git -C "$repo" rev-parse --absolute-git-dir)
export GIT_WORK_TREE=$repo
python3 -IB "$lane/measure.py" bash "$scratch/analysis/wave4/codex/X04/verify.sh" "$drat" "$lrat"
