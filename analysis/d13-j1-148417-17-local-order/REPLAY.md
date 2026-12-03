# Signed (148417,17), exact native-order exclusion

Use the pinned original input directory, source files and exact signed atlas from [#3303](https://github.com/Samsen879/a303656/pull/3303). Place the published atlas receipt and most recent owner-31 tile receipt from [#3314](https://github.com/Samsen879/a303656/pull/3314) where specified by the verifier. The owner-31 exact order implication is inherited from [#3214](https://github.com/Samsen879/a303656/pull/3214). The replay verifies all native band probes and the genuinely different original sign.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B d13-j1-148417-17-local-order.py "$INPUTS" "$PR3158" "$PR3285_PROOF" "$PR3038_REPLAY" | cmp d13-j1-148417-17-local-order-receipt.json -

The AP prime sieve and reverse traversal compare the exact necessary half-order gate. Neither previous product nor any new stock product is evaluated. The receipt exhausts this signed shallow key, not all original D13.
