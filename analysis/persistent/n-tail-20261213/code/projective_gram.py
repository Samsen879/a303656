#!/usr/bin/env python3
"""Here: python3 -I -B -S code/projective_gram.py"""
from fractions import Fraction as F
from collections import Counter
from math import gcd
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from gram_multiple import rank_sparse,gram,det
from projective_curve import area,N
from rms_window import log


def impose(rows,j):
    # Exact lattice intersection with the coordinate hyperplane indexed by j.
    rows=[dict(h) for h in rows]
    a=next((i for i,h in enumerate(rows) if h.get(j,0)),None)
    if a is None:return rows
    rows[a],rows[-1]=rows[-1],rows[a]
    for i in range(len(rows)-1):
        while rows[i].get(j,0):
            q=rows[-1][j]//rows[i][j]
            x,y=rows[-1],rows[i]
            z={k:x.get(k,0)-q*y.get(k,0) for k in x.keys()|y.keys()}
            rows[-1],rows[i]=y,{k:w for k,w in z.items() if w}
    return rows[:-1]


def check(C,r,c):
    d=max(map(sum,C))
    dx=max(i for i,j in C);dy=max(j for i,j in C)
    assert dy*2>=d and d<=r
    q=20*r+1;M=(q+1)*r+1
    l=min(i+q*j for i,j in C)
    n=max(i+q*j for i,j in C)-l
    assert 4*r*d<n<=22*r*d and M+n<=45*r*r
    I=list(product(range(r+1),repeat=2))
    J={i+q*j-l for i,j in product(range(r+dx+1),range(r+dy+1))}
    K={i+q*j for i,j in I}
    sel=[{(i+a,j+b):x for (i,j),x in C.items()} for a,b in I]
    full=det(gram(sel));assert full>0
    success=False
    for z in (1,-1,5):
        A=[{s+i+q*j-l:x*z**j for (i,j),x in C.items()} for s in range(M)]
        assert all(set(A[s])<=J for s in K)
        B=[{i:x for i,x in A[s].items() if i not in J} for s in range(M) if s not in K]
        if rank_sparse(B,1000003)==len(B):success=True
        if abs(z)==1:
            assert gram([{k:w*z**j for k,w in A[i+q*j].items()} for i,j in I])==gram(sel)
        c['box']+=1
    assert success
    for n,k in ((1,1),(2,1),(3,2),(4,3)):
        tt=k*r
        mu=min(n*i+k*j for i,j in C)
        b=(tt-1)//n
        if b<d:continue
        A=area(tt,k,n);B=area(tt-mu,k,n)
        lead=max(C,key=lambda t:(sum(t),t))
        # Columns identifying the degree <=b multiples of C.
        forbidden={(lead[0]+i,lead[1]+j) for i in range(b-d+1) for j in range(b-d+1-i)}
        forbidden.update((i,j) for i,j in I if n*i+k*j<tt and i+j>b)
        assert len(forbidden)==A-N(b)+N(b-d)
        U=sel
        for ij in sorted(forbidden):U=impose(U,ij)
        assert det(gram(U))<=full
        low={(i,j) for i,j in I if n*i+k*j<tt}
        W=[{a:h[a] for a in low if a in h} for h in U]
        m=rank_sparse(W,1000003)
        assert m>=B-len(forbidden)
        high=sorted({a for h in U for a in h if a not in low})
        lost=0
        for x in high:
            if len(U)<=m:break
            T=impose(U,x)
            if len(T)<len(U) and rank_sparse([{a:w for a,w in h.items() if a in low} for h in T],1000003)==m:
                U=T;lost+=1
        assert len(U)==m and det(gram(U))<=full
        assert all(not set(h).intersection(forbidden) for h in U)
        c['cuts']+=1;c['removed']+=lost
        c['nonzero']+=m>0;c['tail kept']+=any(set(h)-low for h in U)


def params(c):
    for d in (1,2,5,10**3,10**12,10**25):
        for w in (1,2,10,10**6,10**30):
            r=8*d*w;x=F(d,w)
            T=1+log(2*d)
            assert 11*d*r*log(22*r*d)+16*r*r<55*r*r*T
            assert 2*log(2*r+1)<10*(r/x)*T
            assert r*x>=8*d*d and r*x<=9*d*d
            assert 2*9*211*4<128**2
            c['constants']+=1


if __name__=='__main__':
    c=Counter()
    for d in (1,2,3,4):
        for r in range(d,min(7,d+4)):
            check({(1,0):1,(0,d):-1},r,c)
            check({(d,0):5,(0,d):2,(0,0):-7},r,c)
    params(c)
    print(c)
