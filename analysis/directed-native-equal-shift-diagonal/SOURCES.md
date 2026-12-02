# Exact source pins

| Local input | SHA-256 | Included source |
|---|---|---|
| a303656-signed-finite-prefix.zip | 80c281aff025ad864db5e2f8e81b5798e5fd8d982170cbb98448c2c540ced8ee | Frozen-score arithmetic and sources/PREFIX_REPLAY.txt for the first, prefix and tail budgets |
| a303656-conductor-average.zip | 86118c6ed512d36d6ee24a827ea17b0cd6289ff7466154125d1bd7ece02c16f3 | sources/CONDUCTOR_REPLAY.txt for the independent unequal-shift cost |

**diagonal.py** and **verify.py** are the new arithmetic and controls.
All other Python files are byte-for-byte copies from the signed finite
prefix archive. The proof states the effective diagonal bounds,
including all parity marks and physical endpoints. Use **sha256sum -c
SHA256SUMS** to verify the local files. The replay requires no external
libraries or services.
