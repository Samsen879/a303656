# Exact predecessor overlay

Assemble the flat replay overlay specified in [#3276](https://github.com/Samsen879/a303656/commit/1cf9ecf64086a34cbedcd74e5b2b25807ba0d3dd), adding its StockImage.lean, check_p3_image31.py, and P3-IMAGE31.receipt.json. Add the present delta. The manifest pins the exact overlay, and Python authenticates the original archive and signed handoff. Run bash replay-p3-image-transfer31.sh ORDER_CAPS_ZIP HANDOFF_JSON PATH_TO_LEAN_4_28_0. The exact new signed cuts and signed reverse room are replayed; the earlier image product is byte-pinned, not rebuilt.
