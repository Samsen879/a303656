# Exact predecessor overlay

Use the flat replay overlay specified in [#3249](https://github.com/Samsen879/a303656/commit/303d10d3278df0ed9e14c3191d28cd96f2bdd000), adding its TripleMask.lean, check_p3_triple33.py, and P3-TRIPLE33.receipt.json. Copy the present patch files over that directory. P3-MIXED-FLOOR.SHA256 pins the dependencies and Python checks the original exact archive and handoff bytes.

Run bash replay-p3-mixed-floor.sh ORDER_CAPS_ZIP HANDOFF_JSON PATH_TO_LEAN_4_28_0. This reconstructs the native label tables, signed cuts, and six exclusions without rerunning stock products.
