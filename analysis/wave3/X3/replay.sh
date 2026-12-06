#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
output=${1:-"$root/reproduced"}
mkdir -p "$output"
output=$(cd "$output" && pwd)
(cd "$root" && sha256sum -c SHA256SUMS)
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
"${CXX:-g++}" -std=c++20 -O3 -Wall -Wextra -Werror -Wpedantic "$root/census.cpp" -o "$tmp/census"
"$tmp/census" "$output"
python3 "$root/summarize.py" "$output"
python3 "$root/verify_point.py" --directory "$output" | tee "$output/verification.log"
gzip -dc "$output/by_index.csv.gz" > "$output/by_index.decoded.csv"
(cd "$output" && sha256sum -c "$root/OUTPUTS.sha256")
echo "PASS: full census replay matches checked output hashes"
