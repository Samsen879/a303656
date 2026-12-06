Copy check_high_s.py and check_owner35.py from [#3169](https://github.com/Samsen879/a303656/pull/3169), and check_multiprime_allocation.py and MULTIPRIME.receipt.json from [#3216](https://github.com/Samsen879/a303656/commit/fc6afd7c711441507f01941d410282b109597fa0). The exact source hashes are in P3-29TRIPLE.SHA256. Supply the original caps and signed handoff pinned by the predecessor.

Replay with bash replay-p3-29triple.sh ORDER_CAPS_ZIP HANDOFF_JSON. Its two exact traversals and true omission countercontrol exclude only the stated p3-only original row.
