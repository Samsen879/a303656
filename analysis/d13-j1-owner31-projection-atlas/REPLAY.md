# Original j=1 owner-31 projection atlas

For an original signed height band L <= p*q <= U, intersect the q-class with the closed integer length interval and the stock floor. If U-L >= (D+1) floor(U/B), with p,q >= B, the interval contains a q-class address before the stock floor and relative-order conditions. In the smaller-p role both remaining conditions are lower bounds on q, already rounded to the same class; their maximum fits iff each fits separately. In the larger-p role the ceiling p minus the backward CRT offset is rounded to the class. The prior interval, lower stock floor, and new upper bound have a common class address iff their three exact endpoint comparisons pass. This reduces each role to a clipped interval in the p class. The script preserves both original square gates. This is a projection of the arithmetic constraints, not a substitute for primality, stock divisibility, or either integer norm equation.

The exact receipt gives 47 live keys, 42 with owner-31 projections, 18 CRT classes, and 2,070 typed allocations. Three original signed keys share 685,815 addresses, and the existing stock-unit products remove exactly the covered portions as accounted in the receipt. No new product or complete key closure is claimed.

To replay, use the pinned public source overlay and original receiver sources from [#3296](https://github.com/Samsen879/a303656/pull/3296). Use the published owner-31 receipts in the exact immutable commits of [#3296](https://github.com/Samsen879/a303656/tree/290c034ea5a4ad49fbd3e0c8aee84af51458bab9/analysis/d13-j1-279089-17-owner31) and [#3300](https://github.com/Samsen879/a303656/tree/848372874450d3f24d4aa0ac7b5b35176455e3fc/analysis/d13-j1-148417-1-owner31). All inputs are byte-pinned by the verifier.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B d13-j1-owner31-projection-atlas.py "$INPUTS" "$PR3158" "$PR3285_PROOF" "$PR3038_REPLAY" "$RECEIPT_279089" "$RECEIPT_148417" | cmp d13-j1-owner31-projection-atlas-receipt.json -
