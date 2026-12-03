# Exact #765 replay

Use the byte-pinned [priority graph #3328](https://github.com/Samsen879/a303656/tree/8665f226d01d26ab98e57d6265552c8081f9e70c/analysis/wave469-priority-765-774-dependency-graph) as GRAPH. It authenticates the historical original proof and frozen-input edge. The direct CRT checks and exact normalized size inequalities do not instantiate the enormous original X coordinate.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B A303656_Wave470_replay.py --graph "$GRAPH" | cmp ROOT_REPLAY.txt -

The identified family of shifts is excluded at ordinary height. Other shifts and possible balanced factorizations remain a separate obligation.
