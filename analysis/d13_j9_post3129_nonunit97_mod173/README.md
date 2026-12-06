# Original D13 j=9 continuation after #3129

The original fixed-U signed keys (97,1) and (97,17) are excluded.
Four of the 74 original signed keys remain open.

| Signed key | Live bands | Live original addresses | Through 223 | Through 173 | Block-31 gcd |
|---|---:|---:|---:|---:|---:|
| (97,1) | 21 | 53,062,524,695,226 | 23,042 | 4,793 | 1 |
| (97,17) | 21 | 53,062,524,695,227 | 23,068 | 4,785 | 1 |

All 9,578 scalar stock gcds were 1. Independent modular products
matched the full receipt, including both block-31 groups.
The combined local run took 96.1 seconds.

## Nonunit mod 97 and the one additional prime

The two original signed keys share E = 4,288,103,793,505,116,339,037,649,621,089.
Both v97(E) and v97(N) equal 1. Division by E is exact, and the
native residual-prime floor 296,728,550,909 makes a possible u a
97-unit. The original trace for e=Eu is
T = g(N/E)u^(-1) - 13HEu. At 97 it is 11/u. The original square
radicands are 23 - (11/u)^2 and 40 - (11/u)^2. Clearing by the
unit square u^2 independently gives 23u^2 - 121 and 40u^2 - 121.
The two tests agree on exactly 20 nonzero u classes. A true signed
in-height address has u=2 mod 97 and gives (17,34), which rejects.
Applying the former unit table to that u would give (1,18) and accept.

The exact count with that nonunit reading and the existing other
gates is 46,110. The only added prime is 173. The actual E is
a unit at 173. The native constants gN, 13H, sigma, sigma+52A are
70, 158, 113, 61 modulo 173. The two exact gates using T=70/e-158e
and clearing by e^2 agree on 36 unit e classes. The ordered 173
histograms over the old survivors give the exact counts in the table.
The receipt includes a native signed address that passes the old
gates and fails the new gate with radicands (112,60).

Both signed keys have v17(E)=0 and preserve their distinct endpoint
conditions. The cache uses the physical initial address as well as E
so the two signs cannot share entries. Each sign has a separately
checked, full Python/C++ 50-million-index control prefix. All live
allocations contain block 31. The native proof verifies the stock
orders and exact ownership in original N/E. In (97,1), residue 1,
replacing the actual block 31 with actual block 29 uncovers the
original singleton (31). Any scalar nonunit would enter literal
divmod(N,e) and both original integer squares if integral.

## Replay

The pinned
[#3129 package](https://github.com/Samsen879/a303656/tree/3ae033376562b42efa9d9826fa65db3a4591904d/analysis/d13_j9_post3124_two_stock_keys)
supplies its replay, projection digests and original receipt. The
receipt can be restored from its four public ASCII parts. Its SHA is
ae5d2f5dbd222c2a7595348ef465e33584ec1e357b115f787624754c3aabb192.
Use all the earlier arguments documented by #3129, with #3117's
pinned census compiled in the directory passed to `--local`.
Append `--prior-3129` to those exact arguments.

```sh
sha256sum -c SHA256SUMS
python3 -B verify_projections.py --inputs /path/to/native-inputs
python3 -B replay.py "$@" --prior-3129 /path/to/3129 --product-only --verify-dir .
```

The short checker independently verifies both signed projection
digests, actual endpoints, all exact histograms, original stock
ownership, unit folds and the true wrong-block control. Omitting the
mode flag runs the scalar path and compares modular products.
Use `--count-only` to regenerate the candidate receipts without stock
tests. The engine and wrapper together enforce the 30,000 combined
count before entering the stock-test branch.
