# Fixed-U D13 j=9, (633313,17), block-31 singleton

This replay starts from the singleton receipt in immutable
[#3021 at afce3509](https://github.com/Samsen879/a303656/commit/afce35094cbf8d84491ebf1eda56d9ed6b516f84).
The original receiver is 1694572635. It closes only the allocation
where (u) is one prime divisor of block 31.

| Necessary projection | Addresses |
|---|---:|
| Incoming mod-11 and mod-41 continuation | 68,649,185 |
| Exact join of nine nontrivial square gates | 6,343 |
| All original unit gates, including 7 and 13 | 5,042 |
| Exact block-31 divisors | 0 |

All 5,042 scalar gcds with the exact block-31 stock are 1. Direct
division remainders independently exclude every full divisor.
The compact join never generates the incoming 68-million-address
stream or multiplies a progression. The paired branch at this key
and other (j=9) keys remain outside this certificate.

## Replay

Collect the four byte-pinned inputs in [INPUTS.md](INPUTS.md).
Run with Python 3 and its standard library.

```sh
sha256sum -c SHA256SUMS
python3 -B replay.py --inputs /path/to/public-inputs | cmp receipt.json -
```

The receipt binds the sorted candidate indices and the exact
scalar stock tests by separate SHA-256 commitments. Both CRT join
directions reproduce the full ordered index list. A direct
gate check also agrees on four literal 4,096-index samples.
A positive projection control is (i=228571). Index 1 passes
the two incoming gates and fails the later ones. The exact-divisor
positive control injects the positive projection integer into a
test modulus. A second toy control distinguishes a partial gcd
from full divisibility. Both toy controls are separate from the
original stock tests.

See [PROOF.md](PROOF.md) for the exact join, the operation and
space bounds, and the connection to the original quotient.
