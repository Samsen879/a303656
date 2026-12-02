# D=13 fixed-U: two independent window receipts for the same 769 lane

The exact old-engine comparison covered every window, 16 for block 33 and then 15 for block 32. The original admissible-address ledger drops by 5,311,113,767 and 12,278,905,244, respectively, and ends at 1,125,170,414,385 across six open pairs. The modular supersets logged by the replays are different counts, not the literal ledger. Neither replay closes all D=13.

The two source proofs are PROOF-33.md and PROOF-32.md. Validate with `sha256sum -c SHA256SUMS` and `python3 unpack_parents.py`, then follow REPLAY.md. For 33 substitute `verify_qp2_block33_769.py` for `verify_qp2_block32_769.py` using the same freshly built four workers. Both root runs used --compare and the native seed worker. Archive and replay chain: #2657, #2651, #2647, #2642.
