#!/usr/bin/env python3
"""Self-contained finite certificate of ordinary obstructions in every prefix."""
from pathlib import Path
from fractions import Fraction
from math import isqrt,prod
import json

rows=json.loads(Path(__file__).with_name('flexible_lift_union_budget.json').read_text())
for row in rows:
    J,w=row['J'],row['cutoff'];em,counts={},{}
    assert len(row['reference_witnesses'])==J
    for j,(p,e) in enumerate(row['reference_witnesses']):
        q=12*j+7
        assert p>3 and p%4==3 and all(p%t for t in range(2,isqrt(p)+1))
        assert e%2 and q%p**e==0 and q%p**(e+1)!=0
        em[p]=max(em.get(p,0),e)
        if p>w:counts[p]=counts.get(p,0)+1
    P=prod(p**(e+1 if p<=w else 1) for p,e in em.items())
    sigma=sum((Fraction(k,p) for p,k in counts.items()),Fraction());S=sum(counts.values())
    assert P==row['P0'] and S==row['S'] and sigma<1
    assert sigma==Fraction(row['sigma_numerator'],row['sigma_denominator'])
    L=S*sigma.denominator//(sigma.denominator-sigma.numerator)+1
    g=row['universal_unused_bits'];assert L==row['required_lifts']
    assert (1<<g)>=P*L>(1<<(g-1))
    # Uniformly in the frozen prefix and forbidden residues:
    # admissible lifts >= floor(2^g/P); good >= lifts*(1-sigma)-S > 0.
    assert ((1<<g)//P)*(1-sigma)>S
    print('PASS: all Sun prefixes, J=',J,'unused bits=',g,'required lifts=',L)
print('Only a sufficient budget is certified, not an optimality theorem.')
