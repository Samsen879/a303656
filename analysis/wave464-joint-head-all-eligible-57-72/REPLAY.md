# Exact replay

Prepare the pinned public source layout as in [#3286](https://github.com/Samsen879/a303656/pull/3286). In addition to those inputs, place the byte-pinned Wave 461 and 462 helpers from [#3291](https://github.com/Samsen879/a303656/tree/243a3897ea4e89ff25c17128645666d227fd442f/analysis/wave462-joint-head-earlier-windows) at ROOT, and add the pinned Wave 362 best-onsets JSON described in the proof. The optional input SCORES for the complete root replay is the public immutable slice-totals JSON linked in #3286.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B A303656_Wave464_joint_head_block.py "$ROOT" --scores "$SCORES" | cmp ROOT_REPLAY.txt -

The proof preserves the distinct start of each row and compares the stated first threshold to the identified indexed comparators. Audit of the complete combined historical Pareto envelope is separate.
