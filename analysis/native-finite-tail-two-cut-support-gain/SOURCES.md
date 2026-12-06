# Exact source pins and replay

| Local archive | SHA-256 | Material used |
|---|---|---|
| a303656-active-signed-tail.zip | 3c9334e26213eb5173dde65e0528d2e6f822621332825ced9175281f57f422bd | Frozen score, kernels and order envelopes, plus sources/TAIL_INPUT.md and sources/PLANE_INPUT.md |
| a303656-signed-finite-prefix.zip | 80c281aff025ad864db5e2f8e81b5798e5fd8d982170cbb98448c2c540ced8ee | Exact label summaries and directed finite prefix endpoints in sources/PREFIX_REPLAY.txt |
| a303656-directed-repeats.zip | 6993f46a034fb3cc22bcba3ee3d27151877d8a2432342db0ef4f7de6e2b88f8d | Directed physical diagonal allowances in sources/REPEAT_REPLAY.txt |
| a303656-conductor-average.zip | 86118c6ed512d36d6ee24a827ea17b0cd6289ff7466154125d1bd7ece02c16f3 | Independent unequal-shift bounds and frozen absolute score masses in sources/CONDUCTOR_REPLAY.txt |

The new code is **native_tail.py** and **verify.py**. The other
Python sources retain the exact bytes of the named inputs.
The finite first moments are recomputed with the pinned endpoint
and lattice formulas. The archived directed prefix, repeat and
analytic decimals are used as rational bounds. The package build
checks them against the pinned replay logs.

Run **sha256sum -c SHA256SUMS** to check local bytes and
**python3 -B verify.py** to replay offline with the standard library.
