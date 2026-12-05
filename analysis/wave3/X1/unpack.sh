#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
sha256sum -c SHA256SUMS
cat data/frozen-data.tar.xz.* > frozen-data.tar.xz
cat data/graph.json.xz.* > graph.json.xz
sha256sum -c PACKING.sha256
tar -xJf frozen-data.tar.xz
grep -E '  (inputs.json.gz|refs_snapshot.tsv|closure_B.txt|closure_C.txt|labels_proposed.csv)$' SOURCE.sha256 | sha256sum -c -
xz -dc graph.json.xz > graph.json
sha256sum -c GRAPH.sha256
gzip -n -6 -c graph.json > graph.json.gz
