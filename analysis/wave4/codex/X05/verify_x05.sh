#!/usr/bin/env bash
set -euo pipefail

x05="$PWD/analysis/wave4/codex/X05"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
(cd "$x05" && sha256sum -c SHA256SUMS)
python3 -B "$x05/stage_x05.py" "$tmp"
(cd "$tmp" && sha256sum -c "$x05/SHA256SUMS")
python3 -B "$x05/check_x05.py" "$tmp"
python3 -B "$x05/check_x05.py" "$tmp" --acp-gcd
