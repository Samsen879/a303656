# Original D13 j=9 signed keys (951473,1) and (951473,17)

Both keys are excluded under the original fixed-U low-s qp3 conditions.
The two new checks leave exactly 6,266 distinct candidates across the
two signs. Their gcds with the authenticated block-31 × block-33 stock
are all 1. The other 47 open signed keys are outside this result.

| Sign | Nine inherited wheel gates | All inherited gates | Also mod 29 | Also mod 53 | Nonunit stock gcds |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 25,121 | 19,960 | 6,812 | 3,091 | 0 |
| 17 | 25,296 | 20,016 | 6,927 | 3,175 | 0 |

## Input and replay

Use the ten compact files listed in [#3021 INPUTS.md](https://github.com/Samsen879/a303656/blob/afce35094cbf8d84491ebf1eda56d9ed6b516f84/analysis/d13_j9_low_s_exact_cover_transfer/INPUTS.md),
plus `scope-replay.py`, `singleton-replay.py`, `signed-route.json` and
`shortlist-replay.py` at the pins and names listed in
[#3035 INPUTS.md](https://github.com/Samsen879/a303656/blob/ede7da1bda819f97ee223f54491f6be134cbf4a0/analysis/d13_j9_next166753_sparse/INPUTS.md).
The `--prior` argument takes the [#3035 receipt](https://github.com/Samsen879/a303656/blob/ede7da1bda819f97ee223f54491f6be134cbf4a0/analysis/d13_j9_next166753_sparse/receipt.json).
All used files are SHA-256 checked. The receiver axes are read from
the already pinned `order-caps.zip` dependency. No new archive is needed.

```sh
set -o pipefail
sha256sum -c SHA256SUMS
python3 -B replay.py --inputs /path/to/inputs --prior /path/to/3035/receipt.json --count-only
python3 -B replay.py --inputs /path/to/inputs --prior /path/to/3035/receipt.json | cmp receipt.json -
```

## Exact gates and coverage

Let \(e=Eu\) with \(E=F\cdot951473\) and \(k=N/e\). For the signed
trace \(T=gk-13He\), the two original square requirements are
\[L^2=\sigma-T^2,\qquad M^2=\sigma+52A-T^2,\qquad \sigma=26(U-B).\]
The replay reconstructs both original axes and verifies integer signed
Gaussian norms, ordinary height, both heads, 49 valuations and 42 inert
conditions for each anchor. The receiver has tag 1694572635. The replay
reconstructs the exact dividend N and verifies its hash and independent
cyclotomic formula.

At \(p=29,53\), \(E\) is a unit. For every nonzero \(u\bmod p\),
substitute \(k\equiv N(Eu)^{-1}\pmod p\) into both square requirements.
The zero class cannot be an actual stock product, since every residual
prime exceeds 296,728,550,909. As a cross-check, multiply the two
radicands by \(e^2\) and compute them using \(gN-13He^2\), with no
inverse. The new gates accept 10 and 24 nonzero classes respectively.
Each sign has in-height controls that pass both gates and fail each
new gate separately. Both passing controls have a nonzero N/e remainder.

The inherited p=41 table uses an additional exact condition. The only
four square-residue classes omitted from its unit table are 8, 12, 29
and 33. In these classes both radicands vanish modulo 41. If both were
squares, \(41^2\) would divide their difference \(52A\), which is 1599
modulo \(41^2\). The checker also projects all unit classes modulo
\(41^2\) directly and reproduces the inherited table.

At 17, \(v_{17}(e)=1\), \(v_{17}(N)=2\). With \(e=17w\), the
trace is divisible by 17. The lower square is 9 modulo 17.
The upper radicand divided by \(17^2\) has residue
\(1-(g(N/17^2)w^{-1}-13Hw)^2\bmod17\). The checker verifies
this against a direct trace at \(17^3\) and applies it on every band.

The two signs have six retained bands each. Their different signed
endpoints and original Hensel roots are checked separately. Both
opposite sparse CRT traversals must agree with each other and the
count-only join. Short direct-coordinate controls independently verify
new-gate membership in every band. No underlying full arithmetic
progression is traversed.

Both ordered allocations (31,33) and (33,31) require one factor from
each of the authenticated coprime stocks. The stock product divides
the exact N/E. A unit gcd excludes both allocations at once. The
replay retains every nonunit and checks the literal quotient and both
integer squares if a candidate divides the stock with a factor on both
sides. The receipt for this run has zero nonunits.
