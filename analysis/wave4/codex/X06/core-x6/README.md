# CORE-X6 · Actual grouped CRT exclusions

Frozen public integration head `6ac9da3f7d926417984f3f635627376c03bc71cb`
includes [#3837](https://github.com/Samsen879/a303656/pull/3837). For each
of its four rows use its exact open gap, selected base class modulo
`M=1707552`, and its own `fresh_primes` array (sizes 2, 16, 44, 61).
Allow every grouping and every subset of those primes. The conclusion
is that no interior lift of any of these four selected classes completes
its menu by this method.

## Exact lift criterion

Write the base lifts as n = n0 + jM, with n0 the first above the left
endpoint and 0 ≤ j < J. For each survivor s and eligible prime q,
define alpha = (s − n0)/M modulo q, and beta by the same formula
modulo q², using modular inverses. The q clause for s is
j ≡ alpha (mod q) and j ≢ beta (mod q²). Completion is the
intersection over survivors of the unions of their q clauses.

At a common j, assign each covered shift to any prime witnessing its
clause. All shifts assigned to a prime automatically have the same
residue modulo that prime. Conversely, a valid grouped completion
satisfies the intersection. If an assigned group occupies several
classes modulo q², each excludes its own sub-residue of the common
class modulo q. Dropping every q² veto enlarges the intersection and
also includes obstructions with larger odd valuations. Thus an empty
intersection in that relaxation excludes any grouped completion using
these primes, even with arbitrary odd valuations.

## Small witnesses

The replay reconstructs the full distinct shift menus and their literal
panel survivors, and checks zero exclusion by verifying that all shifts
below the right endpoint are at most the left endpoint. It seeds the
search by CRT on the first two witness shifts. When two primes coincide,
the CRT branch exists exactly when the two congruences agree. For each
seeded integer it applies the remaining clauses at that very integer.
The replay evaluates both the relaxed and the exact valuation-one model.

| Open gap | Base residue | Base lifts | Witness shifts in order | Relaxed prefix counts from length 2 | Exact prefix counts from length 2 |
|---|---:|---:|---|---|---|
| (1354, 2000) | 457760 | 0 | — | — | — |
| (1000000, 1594324) | 769832 | 0 | — | — | — |
| (1608123614, 2000000000) | 1231328 | 229 | 48828854, 22808, 268 | 4, 0 | 4, 0 |
| (500000000000, 762939453126) | 201152 | 153986 | 2812, 3134, 78126, 244142812, 1162262092, 6232655788, 652 | 6806, 1331, 243, 30, 2, 0 | 6720, 1305, 238, 29, 2, 0 |

The verifier prints the targets that survive just before the last
clause. Its same-prime control uses shifts 2 and 9 and prime 7.
The lifts 51 and 58 each fail a different square veto, and 65
passes both clauses at once.

Only the pinned base residue in each gap is covered by this result.
Other base residues, primes outside the row's array, and the existence
of genuine A303656 counterexamples remain open here. The replay uses
two CRT-seeded sets of 4 and 6,806 integers, no full target scan, and
no production enumeration.

From the repository root:

```sh
python3 -I analysis/wave4/codex/X06/core-x6/verify.py
```
