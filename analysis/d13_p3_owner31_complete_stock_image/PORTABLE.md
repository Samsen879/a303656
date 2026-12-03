# Exact predecessor overlay

Assemble the flat replay input overlay specified in [#3270](https://github.com/Samsen879/a303656/commit/0b8f8f45348cadb5fe8d4b0bfacf76c3bc93a434), adding its CanonicalLift.lean, check_p3_canonical31.py, and P3-CANONICAL31.receipt.json. Add the present delta. P3-IMAGE31.SHA256 pins the exact overlay; Python authenticates the original source archive and the signed handoff.

Run bash replay-p3-image31.sh ORDER_CAPS_ZIP HANDOFF_JSON PATH_TO_LEAN_4_28_0. The two current image products and all reverse canonical lifts are recomputed; inherited stock products elsewhere are not rerun.
