# Joint affine and clipping first variation

Read PROOF.md for the exact combined norm payment, #2772 signs, rebate, and marked active-switch sign reversal. SOURCES.json gives the immutable revisions and the hashes of the included inputs.

Replay offline with Python 3.10 or newer.

    sha256sum -c SHA256SUMS
    python3 -I -B verify.py
    python3 -I -B verify.py | diff -u REPLAY.txt -

The verifier uses the standard library and archive members only. It runs the byte-pinned #2767 order-allocation arithmetic and checks the #2772 clipping first-variation sign against the direct excess expression at every bin of the finite control. It also verifies the exact removed-mass rebate and the original two shifted floors. The clipping second variation remains separate. The physical cap is unchanged.
