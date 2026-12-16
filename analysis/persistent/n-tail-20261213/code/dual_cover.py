#!/usr/bin/env python3
"""Here: python3 -I -B -S code/dual_cover.py"""
from collections import defaultdict,Counter
from functools import reduce
from itertools import combinations,product
from math import gcd,lcm,prod,ceil
from pathlib import Path
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rms_window import log as ln,lift
from energy import fac,divisors

def expand(pools,limits,s):
    words={():[()]}
    for i,(P,N) in enumerate(zip(pools,limits)):
        step=defaultdict(list)
        tickets=[q for q in P for _ in range(N//(q**(2 if i<s else 1)))]
        for support,group in words.items():
            assert len(group)<=len(tickets)
            for row,q in zip(group,tickets):
                choices=q**(2 if i<s else 1)
                step[support+(q,)].extend(row+(v,) for v in range(choices))
        words=step
    return words

def small():
    out=Counter()
    for pools,limits,s in [(((3,),(5,7),(11,13)),(9,30,192),1),
                            (((3,),(5,7),(11,13)),(9,175,1235),2),
                            (((3,5),(7,11),(13,17)),(6,24,216),0)]:
        words=expand(pools,limits,s)
        qs=sorted({q for w in words for q in w})
        prep={q for P in pools[:s] for q in P}
        wt=[q**(2 if q in prep else 1) for q in qs]
        # Check all assignments by exact cardinality and pairwise incompatibility.
        tot=F(0)
        for key,rows in words.items():
            M=prod(key);d=prod(key[:s])
            assert len(set(rows))==len(rows)<=limits[-1]
            tot+=F(len(rows),M*d)
            out["periods"]+=1
            for z in divisors(M):
                proj=Counter(tuple(v for q,v in zip(key,row) if z%q==0) for row in rows)
                inc=F(max(proj.values())*gcd(z,d)*z,M*d)
                assert inc*M<=z*limits[-1]
                out["projections"]+=1
        assert tot==1
        allwords=[dict(zip(key,row)) for key,rows in words.items() for row in rows]
        for f,g in combinations(allwords,2):
            assert any(f[q]!=g[q] for q in f.keys()&g.keys())
            out['incompatible pairs']+=1
        if prod(wt)<=500000:
            sets={key:set(rows) for key,rows in words.items()}
            for idx in product(*(range(n) for n in wt)):
                sample=dict(zip(qs,idx))
                assert sum(tuple(sample[q] for q in key) in rows for key,rows in sets.items())==1
                out['assignments']+=1
    print(out)

def overlap():
    # Vary cutoffs and repeated powers, including reverse order.
    masks=[]
    for M in (3*5,3*5*7,3**3*5,3*5**2*7,5*7**2):
        for cut in (3,5,7):
            for r in product((0,1),repeat=len(fac(M))):
                slots={(q,a):fac(M)[q] for q,a in zip(fac(M),r)}
                active=frozenset(t for t in slots if t[0]>=cut)
                if active:masks.append((cut,slots,active))
    out=Counter()
    for items in combinations(masks,3):
        if not reduce(frozenset.intersection,(frozenset(q for q,_ in A) for _,_,A in items)):continue
        # A 3-tuple with common centre cannot have 3 different slots
        # unless we give that centre an extra fresh slot.
        q=min(reduce(frozenset.intersection,(frozenset(q for q,_ in A) for _,_,A in items)))
        if any(any(r!=q for r,a in A&B) for (_,_,A),(_,_,B) in combinations(items,2)):continue
        for rev in (False,True):
            used=set();bad=0
            for y,U,A in sorted(items,key=lambda t:t[0],reverse=rev):
                bad+=any(t in used for t in A)
                used.update(t for t in U if t[0]!=q)
            if not rev:assert bad==0
            else:out['reverse misses']+=bad>0
        out['tuples']+=1
    print(out)
    assert out['reverse misses']

def constants():
    for x in (F(0),F(1,7),F(1),F(20),F(10**5)):
        c=ceil(100*(x+2))
        t=10**8*c**6
        assert ln(F(t,2))-2>6*(2+ln(c))
        assert 2*t+201+6*t*t<t**4
        assert 4*ln(t)<F(t,2)
    for delta in (F(1),F(".03"),F(1,10**10)):
        for h in (2,5,10**6):
            k=ceil(100/delta)
            b=(10000*k*h)**4
            u=F(b,2)-12*ln(b)-k
            assert u>10002
            assert 2*u*(1-F(2,k))>b*(1-delta/10)
            assert ln(16*k)+u+(k+2)*ln(2)+ln(b+13)+2*ln(b)<F(b,2)+ln(b)/2
            assert 1<delta*b/(100*h)
            assert 10*ln(b)<F(b,2)
    print("parameters",5,9)

if __name__=='__main__':
    small()
    overlap()
    constants()
