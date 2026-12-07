#!/usr/bin/env bash
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
x=analysis/wave4/codex/X02
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
python3 -I "$x/controls.py" > "$scratch/controls.csv"
cmp "$scratch/controls.csv" "$x/data/controls.csv"
python3 -I "$x/check.py" --controls "$scratch/controls.csv"
python3 -I "$x/check.py" --require-full "$x"/data/F*
python3 -I "$x/controls.py" --panel-samples "$x"/data/F*
python3 -I "$x/summarize.py" > "$scratch/results.md"
cmp "$scratch/results.md" "$x/RESULTS.md"
(cd "$x" && sha256sum -c SHA256SUMS)
