"""Solver-free exact optimum of the inherited x mod 9 menu ledger."""
from fractions import Fraction
from itertools import combinations, product
from math import gcd, lcm, prod

import frontier48 as F48
import weighted as W

DROP = {659, 827, 3187}
ADD = {739, 1831, 2011, 3067, 3319}
S = (F48.S - DROP) | ADD

def branches(c, d):
    if c!=1 or d not in W.HARD:
        return [(None, (None,))]
    return [
        (E, tuple(D for j in range(1,len(E)+1) for D in combinations(E,j)))
        for E,_ in W.domains(c,d)
    ]

def scores():
    R,X,Y=W.base()
    gaps=W.columns()
    assert all(X%W.odd(a)==Y%W.odd(b)==0 for m,a,b in gaps.values())
    sign=W.sign_counts()
    split=W.histograms(gaps)
    table={}
    for c,d in product(range(2),range(18)):
        opts=sorted({D for E,V in branches(c,d) for D in V})
        ledger=W.ledger(R,c,d,[(D,12000) for D in opts])
        beta=[
            tuple(W.union_beta(R,g,c,d,D) for g in
                  (W.A if D is None else ((163,),)+W.A[1:]))
            for D in opts
        ]
        weights=[{} for D in opts]
        for p,(m,a,b) in gaps.items():
            a,b=W.odd(a),W.odd(b)
            g=gcd(a,9) if m!=p or opts[0] is not None else 1
            count=[[sum(x%g==r for x in D) for r in range(g)] if D else [1]*g
                   for D in opts]
            if m==p:
                caps=W.exact(p,a,b,c,d,g,count)
            else:
                caps=[max(sum(w*h for w,h in zip(v,t))
                          for t in zip(*split[p,c,d])) for v in count]
            for i,(v,k) in enumerate(zip(count,caps)):
                atom=Fraction(k,sum(v)*(a//g)*b)
                weights[i][p]=W.unit(atom*prod(
                    t for q,t in zip(W.Q,beta[i]) if lcm(a,b)%q))
        for i,D in enumerate(opts):
            assert ledger[i][0]==D
            fail=Fraction(sign[c,d],5*203**2)*prod(beta[i][j] for j in (0,2,3))
            table[c,d,D]=W.T-ledger[i][2]-W.unit(fail),weights[i]
    assert len(table)==900
    return table

def main():
    T=scores()
    assert len(S)==50 and W.SIX<=S
    assert len(W.columns().keys()-S)==30
    A=[(c,d,E,V) for c,d in product(range(2),range(18)) for E,V in branches(c,d)]
    assert len(A)==180
    def margin(c,d,D,chosen):
        b,w=T[c,d,D]
        return b-sum(w[p] for p in chosen)
    def low(chosen):
        return min((max((margin(c,d,D,chosen),D) for D in V),
                    c,d,E) for c,d,E,V in A)

    E=(1,5,7,8)
    assert low(S)==((5765855,E),1,0,E)
    tight1=next(x for x in A if x[:3]==(1,6,(1,2,7,8)))
    assert max((margin(1,6,D,S),D) for D in tight1[3])==(72884707,(1,2,8))

    # Independent upper certificate: one real target branch, all 15 subdomains.
    def label(p,x):
        return (pow(3,1+2*x,p)+1)%p
    assert (label(7,0),label(19,2))==(4,16)
    assert tuple(x for x in range(9)
                 if x!=4 and label(7,x)!=4 and label(19,x)!=16)==E
    opts=next(V for c,d,B,V in A if (c,d,B)==(1,0,E))
    assert len(opts)==15
    excess=[]
    for D in opts:
        b,w=T[1,0,D]
        excess.append((sum(sorted(w.values())[:51])-b,D))
    assert min(excess)==(599174824,E)
    print("PASS: 50 added; 51 impossible in the fixed menu ledger")
    print("Minimum lower margin",low(S),"minimum 51-row excess",min(excess))

    # All 32 extensions of the previous 48-row set are checked, with every menu.
    best=max((low(F48.S|{p})[0][0],p) for p in W.columns().keys()-F48.S)
    assert best==(-559991391,3319)
    print("Best single addition while keeping every old row:",best)

if __name__=="__main__":
    main()
