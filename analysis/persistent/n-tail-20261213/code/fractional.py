#!/usr/bin/env python3
"""Replay from here: python3 -I -B -S code/fractional.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import product,combinations_with_replacement
from math import prod,lcm,isqrt,factorial
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from batch import matrices,histories
from energy import Cell,fac,divisors,inflation,fk


def root4(t):
    a=isqrt(isqrt((t.numerator<<320)//t.denominator))
    assert F(a,1<<80)**4<=t<F(a+1,1<<80)**4
    return F(a+1,1<<80)


def pair_h(r):
    return prod(F(32+(l%5)+1,32)**e for l,e in fac(r).items())


def check(primes,stat):
    cells=[Cell(*fk.periods(p)) for p in primes]
    r=lcm(*(x.r for x in cells))
    H=histories(r)
    for c in product((0,1),repeat=2):
        for mode in (0,1):
            counts=[];labels=[]
            for p,x in zip(primes,cells):
                z=0 if mode==0 else (pow(3,c[0],p)+pow(5,c[1],p))%p
                pts=fk.fibre(p,c,z)
                counts.append(Counter((i%x.m,j%x.n) for i,j in pts))
                labels.append((x,F(len(pts),x.h*x.g)))
            raw=matrices(labels)
            G=Counter()
            facs=[x.h//x.m*(x.g//x.n) for x in cells]
            for (i,j),d in H.items():
                b=tuple(F(S[i%x.m,j%x.n],f) for S,x,f in zip(counts,cells,facs))
                G[b]+=d/r**2
            bound=F(0)
            sums=[F(0)]*4;plain=[F(0)]*4
            terms=[None,None,[],[]]
            for k in (2,3):
                for t in combinations_with_replacement(range(len(cells)),k):
                    rr=[cells[i].r for i in t]
                    h=prod(pair_h(lcm(rr[a],rr[b])) for a in range(k) for b in range(a))
                    weight=F(factorial(k),prod(factorial(m) for m in Counter(t).values()))
                    terms[k].append((t,weight*h if k==2 else weight/h))
                    w=inflation(lcm(*rr))*raw(t)
                    sums[k]+=w*terms[k][-1][1]
                    plain[k]+=w*weight
            for b,p in G.items():
                S=sum(b)
                P,T=(sum(f*prod(b[i] for i in t) for t,f in terms[k]) for k in (2,3))
                assert S**9<=P**3*T
                bound+=p*S*S*root4(S)
                stat['configurations']+=1
            test=sum(next(iter(G)))**9 if len(G)==1 else bound**4
            assert test<=sums[2]**3*sums[3],(primes,c,mode,len(G))
            stat['tighter']+=int(sums[2]**3*sums[3]<plain[2]**3*plain[3])
            stat['laws']+=1


def local():
    n=0
    for p in (3,5,7,11,17,31,101,499):
        for y in (F(1),F(65,64),F(33,32),F(9,8)):
            # y = p^(z/4), theta=1/4, j=9/4
            A=y**9/p
            if A>F(1,2):continue
            for k in (2,3):
                H=(y**9+k*y**5+(3*y**2 if k==3 else 0))/p
                total=F(0);first=F(0)
                for t in product(range(10),repeat=k):
                    e=max(t)
                    m=sum(max(i,j) for a,i in enumerate(t) for j in t[:a])
                    a=y**(4*sum(t)+(m if k==2 else -m))/p**e
                    assert a<=A**e
                    if e==1:first+=a
                    if e>=2:total+=a
                    n+=1
                assert first==H and total<=128*A**2
    print('local powers',n)


def grid():
    # Complete product rings with a small rational surrogate y_l = l^(z/4).
    n=0
    for L,e in [((3,5),3),((3,5,7),1),((3,5,7,11),1)]:
        y={l:F(32+l%5+1,32) for l in L}
        def F0(r):return prod(y[p]**k for p,k in fac(r).items())
        M=prod(l**e for l in L)
        for k in (2,3):
            def term(t):
                w=[F0(r)**4 for r in t]
                h=prod(F0(lcm(i,j)) for a,i in enumerate(t) for j in t[:a])
                R=lcm(*t)
                return F(inflation(R),R)*prod(w)*(h if k==2 else F(1,h))
            T=sum(term(t) for t in product(divisors(M),repeat=k))
            fact=prod(sum(term(t) for t in product(divisors(l**e),repeat=k)) for l in L)
            assert fact==T
            n+=len(divisors(M))**k
    print('Euler grid',n)


def main():
    stat=Counter()
    for P in ((7,19,163,487),(11,31,151,251,751),(43,71,211,491,1471),
               (23,67,331,727,3631),(23,67,331,463,727,2311),(79,131,547,911,2731),(223,2591)):
        check(P,stat)
    print(stat)
    local();grid()
if __name__=='__main__':main()
