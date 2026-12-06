# Original D13 j=9 signed keys after #3038

This excludes precisely the keys (1155169,1) and (74593,17).
The shortlist consists of the three smallest retained signed
progressions in the 47-key ledger after #3038, ordered by
exact progression size. The third is a count-only control.

| Key | Retained addresses | Inherited gates | Also mod 29 | Also mod 53 | Stock gcds greater than 1 |
|---|---:|---:|---:|---:|---:|
| (1155169,1) | 2,970,454,191 | 38,272 | 13,022 | 5,962 | 0 |
| (74593,17) | 3,285,808,700 | 42,374 | 14,676 | 6,652 | 0 |
| (693617,1) | 4,947,076,841 | 63,644 | 21,989 | 9,905 | Untested |

The first two use 12,614 of the 30,000 allowed scalar stock tests.
The replay uses two opposite finite CRT traversals, an independent
join count, and bounded direct-coordinate controls in all 29 bands.
It records signed height, exact first and last addresses, earlier
covered bands, complete index digests, and one passing and two
failing projection controls per key. Each passing control has a
nonzero original dividend remainder.

## Replay

Use the compact input paths and pins in [#3038](https://github.com/Samsen879/a303656/blob/cb142b18c2ef21124aa16a7814f331f4ce094673/analysis/d13_j9_951473_two_gates/README.md),
which leads to the ten #3021 input files and four named modules or
tables. The `--prior-3035` directory supplies its pinned `receipt.json`.
The `--prior-3038` directory supplies its pinned `receipt.json` and
`replay.py`. The checker invokes individual authenticated helpers
and performs no terminal replay of either predecessor.

```sh
set -o pipefail
sha256sum -c SHA256SUMS
python3 -B replay.py --inputs /path/to/inputs --prior-3035 /path/to/3035 --prior-3038 /path/to/3038 --count-only
python3 -B replay.py --inputs /path/to/inputs --prior-3035 /path/to/3035 --prior-3038 /path/to/3038 | cmp receipt.json -
```

## Unit and nonunit trace

The original signed trace is \(T=g(N/e)-13He\) and the radicands
are \(\sigma-T^2\) and \(\sigma+52A-T^2\). For \(e=Eu\), write
\(E=p^dE_0,\ N=p^nN_0,\ w=E_0u\), where \(p\nmid wN_0\).
All residual stock primes are above the authenticated floor, so
the small gate primes cannot divide u. Exact divisibility requires
\(d\le n\). Whenever \(d\le n\), the trace modulo \(p^r\) is

\[ T\equiv gp^{n-d}N_0w^{-1}-13Hp^dw\pmod{p^r}. \]

Mod 29 and 53 both have d=0 for all sampled keys. The replay
compares the valuation formula with the unit trace and the
independent denominator-cleared radicands in the #3038 checker.
For the first two keys, d=0 at 17 too. For the third, d=1 at 17
and n=2. The trace is then divisible by 17 and the upper
radicand by 17 squared. The replay computes the trace modulo
17 cubed and reads the upper radicand after division by 17 squared.
It verifies the resulting table independently with #3038's depth-one
formula. The general trace identity alone supplies no rules for
cancelling additional common prime powers in other radicands.

The #3038 receiver helper verifies both original seven-row anchors,
their two oriented Gaussian norms, both heads, ordinary height,
49 exact valuations and 42 inert gates per anchor. The receiver
tag is 1694572635. The old mod-41 double-zero exception is also
rechecked from the same receiver.

## Exact stock conclusion

For (1155169,1) both possible unordered allocations are (29,31)
and (31,32), so block 31 intersects every allocation. For (74593,17)
the allocations are (31) and (31,31). Its u is 17 modulo 32,
whereas a repeated block-31 prime would give u=1 modulo 32
because that stock's prime factors are 1 modulo 16. The replay
verifies all participating stock divides the exact N/E.

Every retained address has unit gcd with block 31. The numerical
modular product over each entire admitted window also has gcd 1.
The code retains any nonunit and tests the original N/e and both
integer squares on any candidate dividing a compatible full stock.
The 45 remaining signed keys include the third row above.
