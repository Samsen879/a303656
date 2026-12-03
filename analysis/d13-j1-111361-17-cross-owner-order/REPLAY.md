# Exact mixed owner-order exclusion for signed (111361,17)

Use the four original public source inputs as in [#3318](https://github.com/Samsen879/a303656/pull/3318). Keep the current atlas and receipt of that predecessor next to the replay as indicated by its exact byte pins. No earlier progression product or prior signed scan is repeated.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B d13-j1-111361-17-cross-owner-order.py "$INPUTS" "$PR3158" "$PR3285_PROOF" "$PR3038_REPLAY" | cmp d13-j1-111361-17-cross-owner-order-receipt.json -

The abstract multiplicity-two order selector is not the authenticated reduced stock test. The two distinct complete oriented projections use actual stock order gates and preserve both signed height cuts. This one signed key closes, not the conjecture.
