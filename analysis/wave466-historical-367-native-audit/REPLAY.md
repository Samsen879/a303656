# Exact historical native replay

The standalone JavaScript reconstructs the three seed controls for the historical #357→#360→#367 chain without network or private input. See the proof for the exact source pins and inherited dependencies. It does not recompute the 216-slice census.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    node A303656_Wave466_replay.js | cmp ROOT_REPLAY.txt -
