# Leave-two-out threshold control

PROOF.md gives the exact straddle identity, the conditional moment bound, the two finite marked support controls and the frozen deficit with zero disjoint allowance. SOURCES.json identifies the immutable PR commits and hashes for all included inputs.

Run offline with Python 3.10 or newer.

    sha256sum -c SHA256SUMS
    python3 -I -B verify.py
    python3 -I -B verify.py | diff -u REPLAY.txt -

The standard-library replay verifies the original switch and shifted floors, enumerates both exact support tests, checks 16 ordered-cell second moments for each control, and recalculates the deficit. It reads only files included in this archive. The moment inequality and support claims are distinguished in the proof. No new cap follows.
