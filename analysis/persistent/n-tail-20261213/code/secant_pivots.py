#!/usr/bin/env python3
"""Here: python3 -I -B -S code/secant_pivots.py"""
from math import gcd,comb,factorial,prod
from collections import Counter
from fractions import Fraction as F
from itertools import combinations,product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from hankel_box import det


def phi(B,w):
    # Three formal logarithmic places with integer weights, total price.
    return sum(max(t[v]+sum(w[v][i] for i in b) for b,t in B.items())-sum(w[v].values()) for v in range(3))


def peel(B,h,c):
    # Tighten all one-coordinate projections, with arbitrary tie breaking.
    w=[{i:a for i,a in enumerate(g)} for g in h]
    start=phi(B,w);least=min(map(sum,B.values()))
    for step in range(1000):
        changed=False
        for i in list(w[0]):
            T={b:t for b,t in B.items() if i not in b}
            if not T:continue
            for v in range(3):
                def cost(b):
                    return B[b][v]+sum(w[v][j] for j in b)
                delta=max(map(cost,B))-max(map(cost,T))
                if delta>0:
                    prev=phi(B,w);w[v][i]-=delta
                    assert phi(B,w)==prev
                    changed=True;c['pivots']+=1
                if sum(u[i] for u in w)<0:
                    prev=phi(B,w);B=T
                    for u in w:del u[i]
                    assert phi(B,w)<prev
                    c['drops']+=1;break
        if not changed:break
    else:raise AssertionError
    c['tries']+=1
    assert least<=phi(B,w)<=start or len(B)>1
    if len(B)==1:
        assert least<=phi(B,w)<=start
        c['solved']+=1
    if start<least:
        assert len(B)>1
        c['blocked']+=1


def ordp(x,p):
    assert x
    k=0
    while x%p==0:x//=p;k+=1
    return k


def coeff(i,j,t):
    return [comb(i,k)*comb(j,t-k) for k in range(t+1)]


def col(F0,u,v):
    return [sum(x*u**i*v**(t-i) for i,x in enumerate(f)) for t,f in enumerate(F0)]


def fdpol(H,r):
    # Reconstruct det(F(Z,1)) by Newton interpolation in integers.
    y=[det([col(f,z,1) for f in H]) for z in range(r+1)]
    A=[0]*(r+1);P=[1]
    for j in range(r+1):
        assert y[0]%factorial(j)==0
        b=y[0]//factorial(j)
        for k,t in enumerate(P):A[k]+=b*t
        y=[u-t for t,u in zip(y,y[1:])]
        P=[t-j*u for t,u in zip([0]+P,P+[0])]
    return A


def ev(P,x,y):
    return sum(t*x**i*y**(len(P)-1-i) for i,t in enumerate(P))


def clean(x):
    return abs(x)//(3**ordp(x,3)*5**ordp(x,5))


def small(L,m,S,c):
    a=9**L;b=25**L;q=gcd(a-1,b-1);r=m*(m-1)//2
    D=max(i+j for i,j in S)
    N=factorial(m)*max(1,D)**r
    Z=[[coeff(i,j,t) for t in range(m)] for i,j in S]
    def val(i,j,t):
        return sum(comb(i,k)*comb(j,t-k)*a**(i-k)*b**(j-(t-k))*(a-1)**k*(b-1)**(t-k)
                   for k in range(t+1) if k<=i and t-k<=j)
    T=[[val(i,j,t) for t in range(m)] for i,j in S]
    B={}
    for I in combinations(range(len(S)),m):
        U=[Z[i] for i in I]
        F0=fdpol(U,r)
        x=det([T[i] for i in I])
        assert sum(map(abs,F0))<=N
        assert x%q**r==0
        if not any(F0):
            c['zero minors']+=1;assert not x;continue
        assert F(a)**(sum(S[k][0] for k in I)-r)*F(b)**(sum(S[k][1] for k in I)-r)*ev(F0,(a-1)*b,(b-1)*a)==x
        c['minors']+=1
        if not x:continue
        if a>=(4**(r+2))*N**2:
            while F0[0]==0:F0=F0[1:]
            while F0[-1]==0:F0=F0[:-1]
            J=0
            while sum(F0)==0:
                P=[-F0[0]]
                for w in F0[1:-1]:P.append(P[-1]-w)
                assert P[-1]==F0[-1]
                F0=P;J+=1
            assert sum(map(abs,F0))<=2**r*N
            e=len(F0)-1
            assert len(F0)+J<=r+1
            loss=1 if L%2 and L>=3 else (5*L)**r
            assert clean(x)*2*2**(2*r)*N**2*loss>=a**r
            c['even']+=L%2==0
            c['height']+=1;c['mixed']+=e>0
        # Integers stand for rounded place logs, normalized by a fixed unit.
        B[I]=(abs(x).bit_length()*7,-11*ordp(x,3),-16*ordp(x,5))
    if B:
        for t in (0,L,5*L,15*L,50*L,100*L):
            peel(B,[[t+(i%3) for i in range(len(S))]]+[[0]*len(S)]*2,c)


def realweights(c):
    # Exact push test in ordinary sizes, no rounding logarithms.
    for m in range(1,5):
        a,b=9**3,25**3
        S=list(product(range(3),repeat=2))
        M=[[sum(comb(i,k)*comb(j,t-k)*a**(i-k)*b**(j-t+k)*(a-1)**k*(b-1)**(t-k)
                for k in range(t+1) if k<=i and t-k<=j) for t in range(m)] for i,j in S]
        B={I:det([M[i] for i in I]) for I in combinations(range(len(S)),m)}
        B={I:x for I,x in B.items() if x}
        rows=[[(-1)**j*comb(k,j) if j<=k else 0 for j in range(m)] for k in range(m)]
        for p in (0,3,5):
            def norm(x):return abs(x) if not p else F(1,p**ordp(x,p)) if x else 0
            for f in rows:
                V=[norm(sum(x*y for x,y in zip(f,m0))) for m0 in M]
                for i,x in enumerate(V):
                    if not x:continue
                    H=[(3+u)**2 if not p else F(1,p**(u%4)) for u in range(len(S))]
                    T={I:norm(v)*prod(H[j] for j in I) for I,v in B.items()}
                    Z=max(T.values())
                    W=max(u for I,u in T.items() if i not in I)
                    Q=[y*H[j] for j,y in enumerate(V) if j!=i]
                    limit=F(sum(Q) if not p else max(Q),x)
                    assert min(limit,H[i])*Z>=W*H[i]
                    c['one row']+=1


if __name__=='__main__':
    c=Counter()
    realweights(c)
    for L in (1,3,7,36,37,50,101):
        for m in range(1,6):
            small(L,m,[(0,0),(1,0),(0,1),(1,2),(2,1),(1,4),(5,1),(3,5)],c)
    print(c)
