# Exact disjoint tile planning

Use the six pinned public inputs in [#3303](https://github.com/Samsen879/a303656/pull/3303). Put that atlas's exact Python and JSON plus the [#3307](https://github.com/Samsen879/a303656/tree/58fd6185b0d75bb97a24ea5bd8e93018736862b0/analysis/d13-j1-shared-owner31-62017) receipt next to this checker in the overlay. This is a metadata replay. It imports the atlas checker but does not evaluate either the prior product or the newly planned one.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B d13-j1-owner31-minimal-tiles.py "$INPUTS" "$PR3158" "$PR3285_PROOF" "$PR3038_REPLAY" "$RECEIPT_279089" "$RECEIPT_148417" | cmp d13-j1-owner31-minimal-tiles-receipt.json -

The result extends #3307 to additional signed-key projections and verifies the minimum-count or minimum-padding tiling in their separate hypotheses using exhaustive small controls. No new signed key is entirely excluded; the reserved 757,808-address tile is not yet evaluated.
