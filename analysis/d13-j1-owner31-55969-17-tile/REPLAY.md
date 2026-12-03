# Exact stock product on the second shared owner-31 tile

Use the pinned six-source public overlay in [#3303](https://github.com/Samsen879/a303656/pull/3303). Place its exact Python/JSON and the receipt from [#3307](https://github.com/Samsen879/a303656/pull/3307) and exact metadata receipt from [#3311](https://github.com/Samsen879/a303656/pull/3311) next to the verifier in that overlay. The verifier authenticates those bytes first. No earlier stock product is rerun.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B d13-j1-owner31-55969-17-tile.py "$INPUTS" "$PR3158" "$PR3285_PROOF" "$PR3038_REPLAY" "$RECEIPT_279089" "$RECEIPT_148417" | cmp d13-j1-owner31-55969-17-tile-receipt.json -

This computes exactly one new residue-62017 tile in two ways. Distinct addresses and incidences per signed key are counted separately; no full signed key closes.
