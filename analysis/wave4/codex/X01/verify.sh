#!/usr/bin/env bash
set -euo pipefail

here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
cd "$here"
sha256sum -c SHA256SUMS
temp=$(mktemp -d)
trap 'rm -r -- "$temp"' EXIT
python3 -I replay.py "$temp"
python3 -I independent.py "$temp"
python3 -I audit_tables.py "$temp"
for file in census_full.csv census_sampled.csv equidist.csv equalities.csv.gz violations.txt; do
    cmp -- "$file" "$temp/$file"
done
