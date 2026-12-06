# Exact predecessor overlay

Begin with the exact flat replay overlay specified in [#3245](https://github.com/Samsen879/a303656/commit/56093b9de28373ca421e37ddd83a37fa6baf9540) and add its check_p3_pair33.py and P3-PAIR33.receipt.json. The additionally referenced OrderedTrace.lean is pinned in [#3235](https://github.com/Samsen879/a303656/commit/1b4e553f896fffbe8c4bd8a19d7b24e0ff3bb10b). Copy the current delta files over that same flat directory. P3-TRIPLE33.SHA256 pins all the exact replay inputs, with the original numerical archive pins checked in Python. P3-TRIPLE33.md also records the equivalent patch-based assembly.

Run bash replay-p3-triple33.sh ORDER_CAPS_ZIP HANDOFF_JSON PATH_TO_LEAN_4_28_0. The two native quotient square masks and the new complete owner-33 stock fold are recomputed.
