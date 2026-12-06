# Exact predecessor overlay

Assemble the flat executable overlay specified in [#3259](https://github.com/Samsen879/a303656/commit/eb7ad183d2a2341a618f036db0b880fedba1b48f), adding its JointLift.lean, check_p3_joint23.py, and P3-JOINT23.receipt.json. Add the current flat delta. P3-CAPACITY30.SHA256 lists all pinned inputs; Python authenticates the original caps archive and handoff. Run bash replay-p3-capacity30.sh ORDER_CAPS_ZIP HANDOFF_JSON PATH_TO_LEAN_4_28_0. The current exact owner-30 products are evaluated twice; prior stock products are inherited.
