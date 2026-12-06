# Source pins and exact replay

| Local archive | SHA-256 | Material used |
|---|---|---|
| a303656-native-tail.zip | 3517fda562aa05d32074431f246be93ea1f8c011293024b55709a6a2d2eb749e | Frozen score and all unchanged Python modules, anchor intervals in sources/ANCHOR_REPLAY.txt |
| a303656-finite-window-interface.zip | 7d5d1faa8f08d609e833a4864d2fb41b8738b0b91e3d29a60793624ccaf6652e | Explicit first, prefix and repeat allowances in sources/FINITE_INPUT.md |
| a303656-active-signed-tail.zip | 3c9334e26213eb5173dde65e0528d2e6f822621332825ced9175281f57f422bd | Active row formula and publication comparator in sources/TAIL_INPUT.md and sources/PLANE_INPUT.md |
| a303656-conductor-average.zip | 86118c6ed512d36d6ee24a827ea17b0cd6289ff7466154125d1bd7ece02c16f3 | Averaged completion in sources/CONDUCTOR_INPUT.md |
| a303656-effective-pair-ledger.zip | f6d66b329ae40172304bcfa5c402b4875bb3ff8b0b9f092bdef99e12f159207d | Explicit six-stage unequal-shift pricing in sources/PAIR_INPUT.md |

**verify.py** is new. The other Python modules retain the
exact bytes of the native-tail archive. The package build
checks all input digests, the copied bytes and the two
directed support anchor decimals. The default replay
validates the frozen score and the complete local and
uniform comparison arithmetic with the standard library.

Run **sha256sum -c SHA256SUMS** to check the local bundle
and **python3 -B verify.py** to replay.
