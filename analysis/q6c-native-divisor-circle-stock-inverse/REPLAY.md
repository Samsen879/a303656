# Frozen D13 inverse and denominator-family replay

Reconstruct the original public `D13_fixed_U_mixed_q_order_caps.zip` from
[the immutable #2691 package](https://github.com/Samsen879/a303656/tree/34e9a45740dab59c18303239e30d568f2b555aa5/analysis/d13-true-qp3-f20-fixed-u-closure)
with its public `pinned-parent.json` and `unpack_parent.py`. This package
does not copy any raw archive or unverified provenance. It selects and
byte-pins three mathematical inputs from that archive.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B extract_public_inputs.py "$PUBLISHED_ARCHIVE" fixed_inputs
    bash replay_core.sh

This checks six original-domain exact certificates, including the generic
Gaussian inverse, both real signed allocations, deep-side support and
nonprimitive controls. It does not certify a new full integer witness,
factor the remaining full norm, or prove broad SourceCoverage.

The exact receipt comparison normalizes only the volatile elapsed_seconds
field to a fixed value. All other output remains byte-for-byte pinned.
