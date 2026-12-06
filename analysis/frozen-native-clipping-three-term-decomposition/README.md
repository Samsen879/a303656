# Exact clipping decomposition

PROOF.md contains the interpolation identity, both signed charges for the common-label bound, and the finite marked comparison. SOURCES.json records the #2646, #2761 and #2767 revisions and the six included source hashes.

Run with Python 3.10 or newer.

    sha256sum -c SHA256SUMS
    python3 -I -B verify.py
    python3 -I -B verify.py | diff -u REPLAY.txt -

The replay is offline and uses only the Python standard library and the included files. It checks the 133 target corners, two active signs and one inactive switch, the two directed common-label charges, and the rational comparison for the inherited reciprocal pair bound. The only bound in this increment is the previously derived undoubled common-label payment. The full clipping payment and the frozen physical cap are outside that claim.
