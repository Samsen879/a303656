# Original D13 (1,1) finite route incidence

This replay uses the original j=10 rank row and stock table from
[PR #2841 at c8b6c985ea87c28908af6020c6e45ed57683cbc3](https://github.com/Samsen879/a303656/commit/c8b6c985ea87c28908af6020c6e45ed57683cbc3)
and the order-cap ancestry archive pinned in its `PUBLIC_INPUTS.txt`.
`SOURCE-PINS.json` gives the exact archive and member SHA-256 values.
The rank, original main plan, and input file match the published checksums.

## Independent extraction

The Python standard-library exporter reads the ZIPs without extracting or
executing archived source. It decodes the first anchor, the stock and
the pinned literals, independently evaluates the required cyclotomic
values at 3, and reproduces the anchor commitment. It evaluates the five
two-radicand gate tables on units at 7, 11, 13, 17 and 19. For the original
`(1,1)` row the denominator is a unit at all five, including 17.

The six stock indices give six singleton rules and 21 unordered pairs
with repetition. A singleton uses the supplied order and its original
height floor. A pair uses the order gcd and the product of the two
floors. The exporter evaluates every route on the 323 index residues
after the 17 and 19 reads. It scans one finite 323323-index prefix
period to find the first compatible lift through 7, 11 and 13 for every
surviving lane. It confirms the resulting edges and cover against the
pinned rank row. Neither the extractor nor Lean opens terminal streams.

## Lean checks

`gate_table` checks the inverse witnesses and finite square reads from the
decoded residues of the coefficients. `rule_table` independently builds
all 27 rule rows. `window_and_period` checks the endpoints, that the route
floors lie below the physical window, and the period divisibilities.
`actual_incidence` verifies every row. `lanes_of_matching_index`
projects any index satisfying the decoded late reads and a listed route
congruence. `live_lane_has_native_index` gives a bounded lift satisfying
all five prefix reads and that route congruence for every listed lane.

Exactly two edges survive, `[30,31]` and `[31,33]`. Each has lanes
`[11,49,68,125,163,220,239,277]` modulo 323. The original stock moduli
are used to check that `[31]` hits both and that block 31 has 3,635 bits.
Removing the `[31,33]` route preserves the exact lane union and makes
`[30]` appear to cover the truncated table. The verified incidence
checker rejects this control.

The external extraction premise is that the independently decoded
constants are the intended native prefix inputs. The checks concern the
finite order-and-gate model. Native primality, primitive-order claims,
candidate classification, and terminal verification remain external.

## Cold replay

The two archives are supplied separately. Use Python 3, a POSIX shell
with `realpath` and `sha256sum`, and Lean 4.28.0 Std release commit
`7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`.

```sh
LEAN=/path/to/lean-4.28.0/bin/lean sh replay.sh \
  /path/to/D13_fixed_U_qp3_j10_s1_sixth_raw.zip \
  /path/to/D13_fixed_U_mixed_q_order_caps.zip
```

The pinned Elan toolchain works without setting `LEAN`. The bundled data
can also be checked with `sh replay.sh --lean-only`. Replay checks source
hashes, compiles from clean sources, audits 46 declarations, and runs the
executable controls. The five library sources are unchanged from
`D13-stock-cover-exclusion.zip`, SHA-256
`8be17462377b50b8e540cb5a082f7b18cb5bb81aff46a7b7996c66783ea18654`.
