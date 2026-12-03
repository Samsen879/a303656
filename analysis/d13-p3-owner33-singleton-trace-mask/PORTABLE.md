Retrieve the exact overlay recorded in [#3235](https://github.com/Samsen879/a303656/commit/1b4e553f896fffbe8c4bd8a19d7b24e0ff3bb10b), adding its check_p3_order17.py and P3-ORDER17.receipt.json. The exact input source and receipt bytes are listed in P3-SINGLETON33.SHA256. Use the same original caps and handoff.

Run bash replay-p3-singleton33.sh ORDER_CAPS_ZIP HANDOFF_JSON PATH_TO_LEAN_4_28_0. Both new complete singleton products are recomputed from original physical cuts. Older products are inherited via their exact receipts.
