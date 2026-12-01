Replay with Python 3.10+:
  python3 -I -B -O split_cost.py

This bundle stands alone. The first test certifies exact minimum split
count three on the fixed #2208 chart. Only the old parents at orders
272, 2448 and 139536 vary, with all other choices and phases pinned.
The second test uses S=210 and has minimum count two.

For a generic chart call search(K,S,lo,hi,core,groups,classes,limit).
A group gives its total stock and alternative modes. A mode gives an
integer cost and bounded atom powers whose total equals the stock.
A group contributes one mode and one choice from it. If distinct
refinements within one group can be combined, supply the combined
mode explicitly. Costs are additive across groups and the final
predicate must depend only on the exact physical point (d,U).
The chart has 2U=K+d^2+(S/d)^2. Passed classes are globally disjoint
pairs (residue, modulus) for d. Both U endpoints are inclusive.
Use lo=B+1 and hi=floor sqrt(2B^2+A) for H=A+B^2, n=A+U^2.

The output is the dictionary of least costs for exact hits and a list
of rank brackets. Supplying that list as the last argument replays
the bracket proof independently of bisect. To prove minimum k use
certify(chart,k,predicate,proof_at_k_minus_one,proof_at_k). At k=0 use
an empty lower proof. To prove infeasibility at all budgets, replay at
the sum of the largest mode costs and reject every surviving hit.

Min-plus product convolution within each half keeps a least cost for
each exact product. Products with equal residues but different sizes
cannot be coalesced. The other half and the predicate depend only on
the product itself, so exact-product dominance is lossless. Each join
uses the exact quadratic height slabs and a linear congruence on the
right product, valid also for a nonunit multiplier. Verify a pair of
neighbor-bracket ranks in each fixed-cost sorted residue bucket. The
certifier filters integrality and checks the remaining predicate.
Runtime and storage can still be exponential in the half stocks.
No claim extends past the explicitly supplied fixed chart.
