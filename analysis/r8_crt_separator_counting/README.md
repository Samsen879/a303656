# Exact CRT separator counting for native exponent constraints

A finite block of modular power-label constraints has exponent periods
L,R given by the lcm of the actual multiplicative orders on each axis
(or 1 for a constant axis). Given two blocks, put
g=gcd(L1,L2), h=gcd(R1,R2). Count accepted exponent tuples in each
block's own complete period grouped by x mod g and y mod h, obtaining
tables A and B. Then the exact full count is the inner product of
A and B. The generalized CRT supplies one global tuple modulo the two
full lcms for each pair with matching boundary residues, and none
otherwise. This also applies to weighted counts with multiplicative
weights. It is a sum-product specialization, not a claim of novelty
for CRT or sum-product itself.

In a split with a small boundary this avoids enumerating the full
lcm rectangle. A large shared period can still be expensive. For
larger decompositions, keep all residue information seen by the
unprocessed blocks; multiplying marginal counts loses dependence.

Run `python replay.py` (stdlib, Python 3.9+). At phase (0,0) use
9^x+(5^18)^y and all-avoid target N=20470:
- Moduli (7,23,43,67) and (11,31,47,139) have periods (231,77)
  and (345,115). The shared boundary is x mod 3. Tables
  (0,5831,5593) and (11264,9270,11286) yield 117175968 survivors;
  57462 local cells instead of 235233075, a count of cell visits.
- Moduli (7,169) and (11,19) give 36608 survivors and 1239 versus
  76050 cells. This mixed prime/prime-square control also runs a
  literal full-period check in the replay.

The small negative control uses 7,43,71 over the full period 105×35.
Targets 14149 and 6624 give identical single hit counts (1225,125,63)
and pair hit counts (75,21,1), yet triple hits are 1 and 0 and
all-avoid counts are 2358 and 2359. Thus even exact pair statistics
do not determine exact joint counts in this actual label family.
No implication about selected pairwise bounds or the global integer
representation problem is claimed.
