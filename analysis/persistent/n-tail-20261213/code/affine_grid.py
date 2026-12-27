#!/usr/bin/env python3
"""Here: python3 -I -B -S code/affine_grid.py"""
from math import isqrt,comb
from collections import Counter,defaultdict
from pathlib import Path
from random import Random
from itertools import product,permutations
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk
from rms_window import lift,log

def grid(A,p,st):
    m=len(A)
    assert len(set(A))==m
    I={x:pow(x,-1,p) for x in range(1,p)}
    lines=defaultdict(set);v=Counter()
    for x,y,z in permutations(A,3):
        v[(z-y)*I[(z-x)%p]%p]+=1
    for x,y in permutations(A,2):
        u=I[(x-y)%p]
        for z,w in permutations(A,2):
            a=(z-w)*u%p
            lines[a,(z-a*x)%p].add(x)
    S=sum(k*(k-1)*(k-2) for k in map(len,lines.values()))
    assert S==sum(k*k for k in v.values())
    assert S**2<=35000**2*m**9
    st["grids"]+=1
    st["lines"]+=len(lines)
    st["ordered distinct collinear"]+=S
    for t in sorted(set([2,isqrt(m)+1,m//2+1,m])):
        L=[b for b,q in lines.items() if len(q)>=t]
        if not L:continue
        n=len(L)
        assert n*t*(t-1)<=m**4 and n*t**4<=2**25*m**5
        if n>1800: continue
        c=Counter((a*x+b)%p for a,b in L for x in A)
        g=sum(q*q for q in c.values())
        assert sum(c[x] for x in A)==sum(len(lines[j]) for j in L)
        assert t*t*n*n<=m*g
        # Direct check of the red/blue incidence identity on small rich-line classes.
        if n*m<=300:
            total=sum((b1-u*x+y*u1-b)%p==0 for x,(u1,b1) in product(A,L)
                    for y,(u,b) in product(A,L))
            assert g==total
            st['incidence']+=1
        if n<=200:
            a=Counter(u for u,b in L)
            q=Counter((x,(u*x+b)%p) for u,b in L for x in range(p))
            assert max(m,max(a.values()),max(q.values()))*(t-1)<=m*m
            st['pencils']+=1
def main():
    st=Counter()
    for p in (43,71,101,211,251,401,631,991,1201):
        assert fk.is_prime(p)
        for f in (4,5,6,7,9,10,12,16,20,21,25,30):
            if (p-1)%f==0 and p>2*f*f:
                V=[pow(1-x,-1,p) for x in range(2,p) if pow(x,f,p)==1]
                grid(V,p,st)
        grid(list(range(min(11,isqrt(p//2)))),p,st)
    rng=Random(1903)
    for _ in range(36):
        p=1009
        grid(rng.sample(range(p),rng.randint(3,11)),p,st)
    print(st)
    assert 2*log(1024)+log(2)<32
    assert log(2)<lift('.75')
    assert (3*(2*lift(2**25).root()+1))<35000
    for x in range(1024,40000):
        d=isqrt(x)//16+1
        assert 7*d*d+d<x and d<isqrt(x)/8
        assert 2048*(d+2)*(d+3)>6*x
    print('constants passed')
if __name__=='__main__':
    assert __debug__
    main()
