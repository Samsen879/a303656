# Exact predecessor overlay

Assemble the flat executable overlay specified in [#3266](https://github.com/Samsen879/a303656/commit/369f807c8df2671096eddcb56b72711d7e44f603). Add its check_p3_capacity30.py and P3-CAPACITY30.receipt.json, and the present flat delta. Use the manifest and original pinned source archive and signed handoff. Run bash replay-p3-canonical31.sh ORDER_CAPS_ZIP HANDOFF_JSON PATH_TO_LEAN_4_28_0.

This independently reconstructs the canonical representative, the exact adjacent entry threshold and the two actual prefix controls; new stock scans are not part of the replay.
