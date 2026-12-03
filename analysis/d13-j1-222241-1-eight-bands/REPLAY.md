# Exact cold replay for d13-j1-222241-1-eight-bands

Prepare the byte-pinned public dependency directory from [#3021](https://github.com/Samsen879/a303656/pull/3021), including its scope replay and the singleton replay from [#3024](https://github.com/Samsen879/a303656/pull/3024).
Use the public replay.py and receipt.json from [#3158](https://github.com/Samsen879/a303656/tree/40a449374cda7627e899ea4259c0c81f906e428b), the owner-33 floor PROOF.md from [#3285](https://github.com/Samsen879/a303656/tree/d92dd047874722ffc07c0d06e0152343e672473d), and the original receiver verifier from [#3038](https://github.com/Samsen879/a303656/tree/cb142b18c2ef21124aa16a7814f331f4ce094673). The replay pins all four before evaluation.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B d13-j1-222241-1-eight-bands.py "$INPUTS" "$PR3158" "$PR3285_PROOF" "$PR3038_REPLAY" | cmp d13-j1-222241-1-eight-bands-receipt.json -

Independent root cold run reproduced this JSON receipt byte-for-byte. The conclusions are restricted to the original signed key in the receipt and retain the inherited exact source and quotient implications.
