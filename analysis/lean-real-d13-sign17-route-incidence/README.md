# Original D13 j=10 (1,17) finite route incidence

The inputs are the frozen `rank.json` in the sixth raw archive from
[PR #2841 at c8b6c985ea87c28908af6020c6e45ed57683cbc3](https://github.com/Samsen879/a303656/commit/c8b6c985ea87c28908af6020c6e45ed57683cbc3)
and the order-cap ancestor pinned in its `PUBLIC_INPUTS.txt`.
`SOURCE-PINS.json` gives the exact archive and member digests and distinguishes
the target rank key (1,17) from the (1,1) plan supplying the shared stock
table and six order labels. No (1,1) incidence rows or endpoints are used
as (1,17) inputs.

## Exact results

The Python exporter independently reconstructs the five prefix gate
tables and all 27 original routes, using the pinned first anchor and
stock constants. It finds the signed root by testing three children at
each level, chooses the physical residue by the sign-17 CRT condition,
and clips that progression at the literal physical bounds. It checks the
derived (first, stride, size) against the unique frozen (1,17) rank row.
It opens the archives read-only, executes none of their source, and scans
only one 323323-index prefix period.

The signed physical `e` range along the reconstructed progression runs
from `6052340913597920778347139358395047149397369649583551715889` to
`6182504721181719859612508715470539247832421346645552661905`, inclusive.
The immediately preceding and succeeding progression points fall outside
the literal physical interval. Lean verifies the root-lift trace, CRT
residues, endpoint arithmetic, and preservation of the sign and phase
condition at every index in the progression. Moving the first endpoint in
one stride preserves the sign and last endpoint and fails the endpoint
checker.

The only compatible edges are `[30,31]` and `[31,33]`. Both have lanes
`[19,57,76,133,171,228,247,285]` modulo 323. The exact prefix fiber on
each lane contains 288 parameters `t` in `x = lane + 323*t` for
`0 ≤ t < 1001`, giving 2,304 compatible indices per period. Lean verifies
the lists of parameters and the equivalence to the five decoded reads
and listed route congruence. It verifies the cover `[31]` with the supplied
native stock table. Omitting the `[31,33]` incidence row preserves the lane
union and would let `[30]` pass, but the incidence check rejects the
truncated table.

The external premise is that the independently decoded coefficients and
order labels are the intended native prefix inputs. Candidate
classification, stock primality and primitive-order claims, and
agreement with terminal streams remain external. This is a structural
preparation for the signed row.

## Cold replay

Lean 4.28.0 Std, release commit
`7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`, plus Python 3 and a POSIX
shell with `sha256sum` and `realpath`. From the extracted ZIP:

```sh
LEAN=/path/to/lean-4.28.0/bin/lean sh replay.sh \
  /path/to/D13_fixed_U_qp3_j10_s1_sixth_raw.zip \
  /path/to/D13_fixed_U_mixed_q_order_caps.zip
```

The archives are supplied separately. `sh replay.sh --lean-only` checks
the bundled decoded fixture. A pinned Elan shim works without setting
`LEAN`. The replay rebuilds in a fresh temporary directory and separates
the eight kernel fiber checks into serial modules, and audits
63 declarations. Its library files come unchanged from
`D13-native-low-s-route-incidence.zip`, SHA-256
`4e1157d52943143cb2a1f805949ae251ca15e0beb1f5ba08ba7bc1809dd8f122`.
