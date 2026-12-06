# Exact predecessor overlay

Assemble the flat replay overlay specified in [#3252](https://github.com/Samsen879/a303656/commit/9ca2157b1dc937143b57fe137d0941f29126b627), adding its MixedThreshold.lean, check_p3_mixed_floor.py, and P3-MIXED-FLOOR.receipt.json. Apply the present flat delta there. P3-JOINT23.SHA256 and the Python checker pin the exact executable inputs and original stock archive and signed handoff.

Run bash replay-p3-joint23.sh ORDER_CAPS_ZIP HANDOFF_JSON PATH_TO_LEAN_4_28_0. The same-factor joint residue tool and original compound controls are independently checked; the open-row total is unchanged.
