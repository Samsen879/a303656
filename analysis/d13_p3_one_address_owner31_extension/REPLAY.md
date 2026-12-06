# Portable replay

Prepare the pinned flat source overlay using the portable replay instructions in
[the immutable #3287 reconciliation](https://github.com/Samsen879/a303656/tree/4b7681f8d1b82c528b8fa040fd1d90e58f77afed/analysis/d13_p3_owner33_floor_ledger_reconciliation).
That overlay authenticates the original source and includes the owner-31 image-transfer files from [#3276](https://github.com/Samsen879/a303656/pull/3276).
Copy the six endpoint-extension source/check files listed here into that overlay, not the transcript or this wrapper. Keep the public signed archive and handoff paths used for the inherited root replay.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    bash replay-p3-image-endpoint31.sh "$ORDER_CAPS_ZIP" "$SIGNED_HANDOFF_JSON" "$LEAN_4_28_BIN" | cmp ROOT_REPLAY.txt -

The transcript is produced with the exact public Lean 4.28.0 binary cited in the inherited overlay. The original witness-to-quotient implication and authenticated prefix stock residue remain premises.
