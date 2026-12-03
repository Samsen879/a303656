Obtain the exact overlay described by [#3224](https://github.com/Samsen879/a303656/commit/1d6bdcb432f4cb74a736c9d184751e47117b4929) and add its P3-29TAG1-TAIL.receipt.json. Exact dependencies used by this replay are in P3-OWNER35-FLOOR.SHA256. Supply the same archived order caps and signed handoff.

Run bash replay-p3-owner35-floor.sh ORDER_CAPS_ZIP HANDOFF_JSON. The new owner-35 product is recalculated through both paths; earlier owner-29 products are inherited through receipts.
