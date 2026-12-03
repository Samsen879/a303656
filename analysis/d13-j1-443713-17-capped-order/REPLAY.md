# Multiplicity-safe exact-order filters and a scoped native exclusion

Use the pinned four original public source inputs described in [#3318](https://github.com/Samsen879/a303656/pull/3318). The checker pins exact updated data and the prior signed CRT/order receipts referenced by the source. Keep those files in the replay overlay; no old candidate range is recomputed.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B d13-j1-443713-17-capped-order.py "$INPUTS" "$PR3158" "$PR3285_PROOF" "$PR3038_REPLAY" | cmp d13-j1-443713-17-capped-order-receipt.json -

The saturation of proper-order valuations is not an ownership assertion. Original signed state 1 loses two allocations with distinct role orderings; the 62 others and the original signed key remain open.
