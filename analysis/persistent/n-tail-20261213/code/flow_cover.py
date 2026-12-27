#!/usr/bin/env python3
"""Here: python3 -I -B -S code/flow_cover.py"""
from itertools import product
from math import prod,log,sqrt
from collections import Counter,defaultdict
from fractions import Fraction as F

def cover(pools,budgets,center):
    # A prefix is a product of local constraints.
    tab={():[()]}
    n=1
    for P,M in zip(pools,budgets):
        T=defaultdict(list)
        slots=[q for q in P for _ in range(M//(q+int(center)))]
        for D,rows in tab.items():
            assert len(rows)<=len(slots)
            for q,row in zip(slots,rows):
                T[D+(q,)].extend(row+(r,) for r in range(q+int(center)))
        assert max(map(len,T.values()))<=M
        tab=T;n+=sum(map(len,tab.values()))
    return tab,n

def runtime(pools,budgets,center,large=False):
    T,n=cover(pools,budgets,center)
    A=sorted({q for D in T for q in D})
    # Each point gives a unique direction, except the origin which can choose any.
    # The affine case instead uses the residue of the difference.
    for q in A:
        cnt=Counter()
        for a,b in product(range(q),repeat=2):
            labels=[r for r in range(q+int(center))
                    if (((b-a*r)%q==0 if r<q else a==0) if center else (a-b)%q==r)]
            assert labels
            if center and not(a or b):assert len(labels)==q+1
            else:assert len(labels)==1
            cnt.update(labels)
        assert set(cnt.values())=={q} and len(cnt)==q+int(center)
    C={D:set(terms) for D,terms in T.items()}
    assert all(len(C[D])==len(T[D]) for D in T)
    total=0
    if not large:
        for r in product(*(range(q+int(center)) for q in A)):
            state=dict(zip(A,r))
            assert any(tuple(state[q] for q in D) in T0 for D,T0 in C.items())
            total+=1
    print("center",center,"pools",pools,"D",len(T),"terms",sum(map(len,T.values())),
          "nodes",n,"max",max(map(len,T.values())),"states",total)

def asymptotic():
    for t in [1000.,2000.,1e4,1e5,1e6,1e7,1e8,1e9]:
        # t=log k. Ignore 1/k at this precision, then check with a 1/t reserve.
        a=2*t+log(t/2)
        z=log(a);l=(t+log(16))*(1+1/(t*t))
        v=sqrt(a*t/2)
        bnd=(1-(z/2-8)/a)*v
        assert (t-12)/(1+1/t)>t/3
        assert bnd>l
        print("t, margin per slot, ratio",t,bnd-l,l/v)
    for k in range(1,501):
        for i in (1,k,2*k,1+k//2):
            M=(16*k)**(i+1); q=k**(i+1)
            assert M//(q+1)*4*q>=M
    print('floor extremes',4*500)

if __name__=="__main__":
    assert __debug__
    for center in (False,True):
        runtime(((3,5),(7,11)),(5,24),center)
        runtime(((3,5),(7,11),(13,17)),(6,24,216),center)
        runtime(((3,5),(7,11),(13,17),(19,23)),(6,24,216,2700),center,True)
    asymptotic()
