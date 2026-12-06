# Anchor-strip incidence bounds for prime-field lift blocks

Consider a union of m distinct lines plus at most P points in F_q²
(q prime). Choose a largest parallel class of size d and make those
lines vertical. The starting upper bound is qm+P−d(m−d): each
other line contributes only q−d points outside the anchor strips.

Two other direction classes of sizes a,b have distinct slopes. Their
intersection x coordinates are a fixed nonzero multiple of differences
of the intercepts. [Pollard's truncated sumset inequality](https://doi.org/10.1112/jlms/s2-8.3.460)
implies at least
max_{1≤t≤min(a,b)} t·max(0,min(q,a+b−t)−d)
pair incidences outside the anchor strips. For each t sum the
representation counts truncated at t; removing the d anchor
coordinates loses at most td. Each distinct cross-family pair gives
one point, distinct within this pair of direction classes.

These pair guarantees can be charged in two ways:
- Choose a spanning tree (a star is enough here) on the non-anchor
  classes, and insert them with each parent preceding its children.
  When a class is inserted, its guaranteed intersections with its
  earlier parent each reduce the new contribution by one. It does
  not matter if a point was also charged at a different insertion.
- With any k chosen classes, a point incident to r of them contributes
  r choose 2 pairs and r−1 duplicate incidences. The duplicate count
  is at least ceil(2 times the pair lower bound / k). The replay uses
  prefixes ordered by class sizes, and takes the best correction.

There is an extra geometric rigidity gate if d=3, q>3, and k≥5 of
the other classes have size 2. For two such slope classes i,j to
intersect only on the three anchor strips, their two-element intercept
sets have gaps equal up to sign; otherwise their difference set has
four elements. The three projected coordinates are then an arithmetic
progression equal to the anchor levels. Its step g is unique up to
sign because q>3. For any fixed slope m_i and intercept gap δ_i only
m_j=m_i±δ_i/g can be fully confined. If the anchor is not a progression,
none can. Thus the graph of pairs with at least one intersection
outside the anchor strips has minimum degree at least k−3. For k≥5
it is connected (each component would have size at least k−2). Use a
spanning tree to charge k−1 duplicates; attach other classes as leaves
using the usual guarantee for a size-two parent. Take the maximum of
the separate corrections, not their sum.

## Native controls

The two programs recompute actual order cores and prime-field
direction/cap records. Run `python replay.py` for literal row-subset
enumeration at the old 25-row F19 case from #158. For m=20,21,22
the respective corrected maxima are 359,360,371; the first two are
strictly below 361. The newer finite #166 panel already supersedes
this cutoff; the result here is an improved reusable incidence bound.

Run `python transfer.py` for an independent profile dynamic program
and transfer. It tracks the sizes of the retained line classes and
the largest removable point-cap sum, using actual row identity before
coalescing identical size profiles. In the 33-row F23 lift at cutoff
35803, the case with exactly 23 distinct lines drops from 534 to 528
of 529; other line counts need separate treatment. The tool alone does
not close the entire finite core, the infinite model, or the conjecture.
