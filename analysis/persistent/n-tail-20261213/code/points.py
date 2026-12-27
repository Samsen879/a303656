#!/usr/bin/env python3
"""Here: python3 -I -B -S code/points.py"""
from math import prod,gcd,comb
from itertools import combinations,product
from pathlib import Path
from random import Random
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk


def poly(S):
    a=[1]
    for t in S:
        a=[i-t*j for i,j in zip([0]+a,a+[0])]
    return a
def minus(a,b):
    v=[i-j for i,j in zip(a,b)]
    while not v[-1]:v.pop()
    while not v[0]:v.pop(0)
    return v
def primitive(a):
    if not any(a):return []
    u=gcd(*a)
    while not a[-1]:a.pop()
    return [x//u for x in a]
def gc(a,b):
    a=primitive(a[:]);b=primitive(b[:])
    while b:
        while len(a)>=len(b):
            a=primitive([b[-1]*x-a[-1]*y for x,y in zip(a,[0]*(len(a)-len(b))+b)])
        a,b=b,a
    return a
def minor(P):
    d=max(len(p)-1 for p in P)
    if d==0:return P[0][0]
    basis={}
    rows=[]
    for p in P:
        for i in range(d):
            a=[0]*i+p+[0]*(2*d-i-len(p))
            w=a[:]
            for j in range(2*d):
                if w[j]==0:continue
                if j in basis:
                    v=basis[j]
                    w=[x*v[j]-y*w[j] for x,y in zip(w,v)]
                    c=gcd(*w)
                    if c:w=[x//c for x in w]
                else:
                    rows.append(a);basis[j]=w
                    break
            if len(rows)==2*d:
                return det(rows)
    return 0
def det(A):
    n=len(A)
    last=sg=1
    for j in range(n-1):
        k=next(i for i in range(j,n) if A[i][j])
        if k!=j:
            A[j],A[k]=A[k],A[j];sg=-sg
        for i in range(j+1,n):
            for l in range(j+1,n):
                t=A[i][l]*A[j][j]-A[i][j]*A[j][l]
                assert t%last==0
                A[i][l]=t//last
        last=A[j][j]
    return A[-1][-1]*sg
def examine(S,k,colour,stats,roots=None,force=False):
    if roots is None:roots={}
    seen={};P=[]
    g=[]
    for J in combinations(range(len(S)),k):
        c=colour(J);a=poly(S[i] for i in J)
        if c not in seen:
            seen[c]=a;continue
        d=minus(a,seen[c]);P.append(d)
        assert len(d)<=k
        g=gc(g,d)
        for p,r in roots.items():
            assert r and sum(v*pow(r,i,p) for i,v in enumerate(d))%p==0
        stats['relations']+=1
    if force or (all(S[i+1]>=9*S[i] for i in range(len(S)-1)) and comb(len(S)//2,k)>len(seen)):
        assert P and len(g)==1
        stats['forced']+=1
    if P and len(g)==1:
        D=abs(minor(P))
        assert D and D%prod(roots)==0
        assert D<=(2*(1+max(S))**k)**(2*k)
        stats['rank']+=1
        stats['real']+=bool(roots)
        stats['multiple']+=len(roots)>=2
        stats['nonconstant']+=any(len(x)>1 for x in P)
    stats['total']+=1
def genuine():
    st=Counter()
    for p in fk.inert_primes(5,151):
        h,g=fk.periods(p)
        X,Y=(9,25) if h>=g else (25,9)
        H,f=max(h,g),min(h,g)
        for c,z in product(fk.CLASSES,(1,2,3,7,10,13)):
            if not z%p:continue
            C,D=3**c[0],5**c[1]
            if X==25:C,D=D,C
            F=fk.fibre(p,c,z%p)
            a=sorted((b,a) if X==9 else (a,b) for a,b in F)
            for b,i in a:assert (C*pow(X,i,p)+D*pow(Y,b,p)-z)%p==0
            for k in (2,3,4):
                if len(a)<k+1:continue
                b0=a[0][0]
                r=z*pow(D*pow(Y,b0,p),-1,p)%p
                v=a[:12]
                examine([Y**(b-b0) for b,_ in v],k,lambda J:sum(v[j][1] for j in J)%H,st,{p:r})
            if not F:continue
            # Count translated hits in a small mixed box. Keep multiplicities.
            u=gcd(H,f);N=4
            S=[pow(X,H//u*i,p)*pow(Y,j,p)%p for i in range(N+1) for j in range(N+1)]
            R={pow(Y,b,p) for b,i in a}
            assert all(pow(x,f,p)==1 for x in S)
            assert sum(x*pow(Y,t,p)%p in R for t in range(f) for x in S)==len(a)*len(S)
            st['box']+=1
    # One set of integer S-units, two primes. Use a generator of F_p^* for X.
    for P in ((7,11),(7,19),(11,19)):
        for Y in (9,25):
            S=[Y**i for i in range(15)]
            r={p:next(x for x in range(1,p) if all((x-s)%p for s in S)) for p in P}
            def col(J):
                return tuple(prod(r[p]-S[j] for j in J)%p for p in P)
            examine(S,3,col,st,r)
    print('genuine',st)
def synthetic():
    rng=Random(7)
    st=Counter()
    for k in (2,3,4):
        for i in range(10):
            n=4*k+2
            C=[rng.randrange(3) for _ in range(n)]
            examine([9**j for j in range(n)],k,lambda J:sum(C[i] for i in J)%3,st,force=True)
    # Refine by equal products. For any slope use only the strict side with >= floor(n/2) terms.
    for k,n in ((3,35),(4,29)):
        for X,Y in ((9,25),(25,9)):
            for z in range(3):
                A=[(i,(i+z)%3) for i in range(n)]
                C=[rng.randrange(2) for _ in A]
                col=lambda J:(sum(C[i] for i in J)%2,)+tuple(sum(A[i][t] for i in J) for t in range(2))
                # If using the actual colours instead, check each admissible half directly.
                for v in (range(n//2),range((n+1)//2,n)):
                    assert len({col(J) for J in combinations(v,k)})<comb(n//2,k)
                examine([X**i*Y**j for i,j in A],k,col,st,force=True)
    print('synthetic',st)
if __name__=='__main__':
    assert __debug__
    genuine()
    synthetic()
