# Certify 63 restored rows with a joint CRT block refinement

Start with the exact 62-row certificate in #284 and restore row 3187. The fixed set of 63 passes all 180 original target branches with a complete map of 214 refined leaves. The minimum margin is 150,964,299 units of 10^-12 at direct phase (1,10). The 5/29 event and every prescribed finite qualifying inherited wing remain within the same common-parent statement. The coverage is 348,494 of 348,511 physical rows through five million, with 17 gaps, largest 523. The certificate concerns periodic local avoidance; it is not a height estimate or a pointwise two-square conclusion.

### The nonadditive obstruction and the repair

At phase (1,0), keep the four inherited coordinate blocks (3),(5),(11),(17). Make three new disjoint blocks:
```
(7,13,23,29,31,37,41,47,59,61,67,71,73,83,97)
(19,43,53,101)
(79,89)
```
The blocks absorb 380, 5 and 1 base rows respectively. The 5/29 event reads the 5-block and the first new block, so it receives no discount from either. The exact phase-(1,0) native 63-cheapest excess changes from positive 2,948,036,328 to negative 1,977,002,393 on domain (5,7,8). The actual selected 63-row set has a positive 1,700,247,726 margin there. The root uses the same explicitly weighted subset law and nested independence as the inherited certificate.

Before the last repair, each of the 197 leaves can afford some 63-row set, but a *joint* choice is impossible. On the real (1,6) branch (1,2,5), only that full domain is live for 63. Add its inequality to twice the old direct (0,9) inequality: the 63 cheapest combined charges are 116,094,854,868 while the combined integer capacity is only 114,010,696,587. This obstruction cannot be inferred by optimizing each branch separately.

The direct phase (0,9) gets 18 five-residue leaves obtained by deleting one x mod 3 class to avoid the row-7 target, then one residue mod 9 from a surviving class to avoid the row-19 target. Literal powers check coverage of all 133 genuine target pairs. The worst new leaf is realized by n=10 mod 133 and still clears 46,051,811,919 units. The final budget test verifies every original branch. Sorting all 80 possible charges on the (1,0) branch leaves a strict excess of at least 1,728,538,652 for 64 within this *fixed* ledger, not a general obstruction.

### Replay

Follow [#284](https://github.com/Samsen879/a303656/pull/284) to regenerate the frozen input and collect the pinned helpers, including exact `joint62.py` and `gate5.py` from its verified head `65d5117a24040702161b767e2d801157cd80e0e7`. Use the `tight10.py` in this directory, which adds the scoped raw scores `phase_scores()` helper. Run `python3 -B joint63.py` for the summary or `python3 -B joint63.py --map` for the full branch map. The proof does not need a solver.
