# Whole-window obligation graph replay

Arrange the immutable sources listed in the graph's local_inputs under ROOT, preserving the indicated relative paths. The comparison Python comes from [#3283](https://github.com/Samsen879/a303656/pull/3283); the pinned score JSON and original scalar source layout are given in the public [#3286](https://github.com/Samsen879/a303656/pull/3286) replay instructions. Provide both the Wave 461 and Wave 462 helper Python files at ROOT for the full scalar replay, as in [#3298](https://github.com/Samsen879/a303656/pull/3298).

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B A303656_Wave465_replay.py --root "$ROOT" --w464-full | cmp ROOT_REPLAY.txt -

The historical #356 control computes a specified finite block and three reader joins, not a rerun of the full inherited certificate.
