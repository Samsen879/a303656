# Exact native valuation sieve for the open signed (633313,17) key

Use the pinned four original public source inputs and the verified prior atlas receipts as in [#3329](https://github.com/Samsen879/a303656/pull/3329). The verifier authenticates the exact needed bytes before reading the assumptions. No candidate-wise order scan or stock product is used.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B d13-j1-633313-17-valuation-sieve.py "$INPUTS" "$PR3158" "$PR3285_PROOF" "$PR3038_REPLAY" | cmp d13-j1-633313-17-valuation-sieve-receipt.json -

The normalized square gate after a unique simple Hensel root counts nine of the 289 native lifts, retaining exact signed CRT and physical endpoints. Both native factor shapes remain open. No integer or whole-key exclusion is asserted.
