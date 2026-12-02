# A303656 #2646 degree-one pairing

Read PROOF.md for the uniform bound, the #2761 normalization check, and the two controls. The frozen-prime control is on the original real interval. The marked mod-7 pairing is a separate finite check. No new cap follows.

Replay offline with Python 3.10 or newer.

    sha256sum -c SHA256SUMS
    python3 -I -B verify.py
    python3 -I -B verify.py | diff -u REPLAY.txt -

The verifier reads and checks the included byte-pinned inputs, replays the independent standard-library coefficient-one check for #2529, and verifies the directed order allocation and both new controls. It does not need a repository checkout, external files, third-party packages or network access. The full physical #2646 scaler remains an upstream result with its proof and receipt included. SOURCES.json records the exact PR heads and source hashes.
