# Shared owner-31 product on residue 62017

Use the exact atlas inputs, replay, and receipt of [#3303](https://github.com/Samsen879/a303656/tree/3dc1eda803308c2e87b03056d1d9be390afb9d21/analysis/d13-j1-owner31-projection-atlas). Place the pinned atlas Python and JSON next to the checker. Its six arguments are identical to the atlas. No older product is recomputed.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B d13-j1-owner31-shared-62017.py "$INPUTS" "$PR3158" "$PR3285_PROOF" "$PR3038_REPLAY" "$RECEIPT_279089" "$RECEIPT_148417" | cmp d13-j1-owner31-shared-62017-receipt.json -

The contiguous and residue-lane traversals each certify the same shared interval against the owner-31 stock. Three original key projections are updated, all three remain open; the same-residue far singleton is retained. Missing final and interior subinterval controls yield no whole-interval gcd.
