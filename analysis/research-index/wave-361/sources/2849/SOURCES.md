# Pinned inputs

| Local input | SHA-256 | Included material |
|---|---|---|
| a303656-effective-pair-ledger.zip | f6d66b329ae40172304bcfa5c402b4875bb3ff8b0b9f092bdef99e12f159207d | sources/PAIR_LEDGER.md and unchanged supporting Python modules |
| a303656-active-signed-tail.zip | 3c9334e26213eb5173dde65e0528d2e6f822621332825ced9175281f57f422bd | sources/ACTIVE_TAIL_REPLAY.txt for the independent arithmetic-tail charges |

The included ledger proof carries the determinant completion, wedge,
totient, boundary and mod-60 source references. The new arithmetic
is in **verify.py**. The remaining Python modules are copied directly
from the pair-ledger input with identical bytes, including the
frozen score reconstruction. Run **sha256sum -c SHA256SUMS** to check
the files and **python3 -B verify.py** to reproduce the replay offline.
