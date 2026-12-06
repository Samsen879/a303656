For the source overlay, obtain the original check_high_s.py and check_owner35.py from [#3169](https://github.com/Samsen879/a303656/pull/3169), and the exact HIGH-S-COVERAGE.receipt.json from [#3209](https://github.com/Samsen879/a303656/commit/835630dd9a1ac080bf4c58fe7262fc4a609f73d5). Their SHA-256 pins are in MULTIPRIME.SHA256. Use the archived caps and signed handoff pinned by these dependencies.

The replay command is bash replay-multiprime.sh ORDER_CAPS_ZIP HANDOFF_JSON. It regenerates the exact inventory and adverse, not a complete multiprime exclusion.
