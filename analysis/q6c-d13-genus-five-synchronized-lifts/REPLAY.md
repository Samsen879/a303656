# The independent D=13 genus-five model and an excluded coset

Use the same three exact original public inputs from the immutable
[#2691 archive reconstruction](https://github.com/Samsen879/a303656/tree/34e9a45740dab59c18303239e30d568f2b555aa5/analysis/d13-true-qp3-f20-fixed-u-closure);
the companion frozen-circle inverse package includes a minimal extractor
for the three inputs, which this verifier again pins. No raw archive is
added here.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B verify_genus5_interface.py --inputs "$FIXED_INPUTS" | cmp ROOT_REPLAY.txt -

This certificate treats the simultaneous same-x elliptic lift and one
specified excluded rational coset. It does not convert partial rational
lifts into original integer stock witnesses.
